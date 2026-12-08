"""Read and plot daily Python code size and test counts from Git history.

Adapted from the ``boldtailor`` project to generate the Chapter 5 figure
showing how code size and test count evolve across an AI-assisted scientific
software project. The module can collect daily snapshots directly from any
local Git repository, save or reload them as CSV for self-contained builds,
and render color and grayscale figure variants for the web and print editions.
"""

from __future__ import annotations

import argparse
import ast
from collections.abc import Iterable
from datetime import date, datetime, timezone
from io import BytesIO
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tokenize

import matplotlib.dates as mdates
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

from bettercode.figstyle import LINESTYLES, gray_palette

HISTORY_COLUMNS = (
    "date",
    "commit",
    "package_lines",
    "test_lines",
    "other_lines",
    "total_lines",
    "test_count",
)

LINE_SERIES = (
    ("total_lines", "All Python"),
    ("package_lines", "Package (src/)"),
    ("test_lines", "Tests"),
    ("other_lines", "Other Python"),
)

_COLOR_PALETTE = {
    "total_lines": {"color": "#172554", "linestyle": "-", "linewidth": 2.2},
    "package_lines": {"color": "#0284c7", "linestyle": "-", "linewidth": 1.8},
    "test_lines": {"color": "#d97706", "linestyle": "-", "linewidth": 1.8},
    "other_lines": {"color": "#7c3aed", "linestyle": "-", "linewidth": 1.8},
    "test_count": {"color": "#0f766e", "linestyle": "-", "linewidth": 2.0},
}


def _series_styles(variant: str) -> dict[str, dict[str, object]]:
    """Return per-series matplotlib style kwargs for color or gray rendering."""
    if variant == "color":
        return _COLOR_PALETTE
    if variant == "gray":
        grays = gray_palette(len(LINE_SERIES) + 1)[: len(LINE_SERIES)]
        styles: dict[str, dict[str, object]] = {}
        for idx, (column, _) in enumerate(LINE_SERIES):
            styles[column] = {
                "color": grays[idx],
                "linestyle": LINESTYLES[idx],
                "linewidth": 2.2 if column == "total_lines" else 1.9,
            }
        styles["test_count"] = {"color": "0.00", "linestyle": "-", "linewidth": 2.0}
        return styles
    raise ValueError(f"Unknown figure variant {variant!r}; expected 'color' or 'gray'")


def git(root: str | Path, *args: str, stdin_data: bytes | None = None) -> bytes:
    """Run a read-only Git command without checking out a revision."""
    return subprocess.run(
        ["git", *args],
        cwd=root,
        input=stdin_data,
        capture_output=True,
        check=True,
    ).stdout


def daily_commits(root: str | Path, revision: str = "HEAD") -> list[tuple[date, str]]:
    """Select the last first-parent commit on each UTC committer date."""
    log = git(root, "log", "--first-parent", "--reverse", "--format=%H %ct", revision)
    days: dict[date, str] = {}
    for line in log.decode().splitlines():
        commit, timestamp = line.split()
        commit_date = datetime.fromtimestamp(int(timestamp), timezone.utc).date()
        days[commit_date] = commit
    return sorted(days.items())


def python_files(root: str | Path, commit: str) -> dict[str, str]:
    """Return regular tracked Python paths and blob IDs, excluding symlinks."""
    entries = git(root, "ls-tree", "-r", "-z", commit).split(b"\0")
    files: dict[str, str] = {}
    for entry in filter(None, entries):
        metadata, path = entry.split(b"\t", 1)
        mode, _kind, oid = metadata.split()
        if mode in (b"100644", b"100755") and path.endswith(b".py"):
            files[path.decode("utf-8", errors="surrogateescape")] = oid.decode()
    return files


def read_blobs(root: str | Path, oids: Iterable[str]) -> dict[str, str]:
    """Read each unique source blob once using Git's batch protocol."""
    sorted_oids = sorted(set(oids))
    if not sorted_oids:
        return {}
    payload = "".join(f"{oid}\n" for oid in sorted_oids).encode()
    stream = BytesIO(git(root, "cat-file", "--batch", stdin_data=payload))
    sources: dict[str, str] = {}
    while header := stream.readline():
        oid, _kind, size = header.split()
        raw = stream.read(int(size))
        stream.read(1)
        encoding, _ = tokenize.detect_encoding(BytesIO(raw).readline)
        sources[oid.decode()] = raw.decode(encoding)
    return sources


def count_tests(source: str) -> int:
    """Count top-level test functions and direct methods of Test-prefixed classes."""
    nodes = ast.parse(source).body
    functions = (ast.FunctionDef, ast.AsyncFunctionDef)
    total = sum(
        isinstance(node, functions) and node.name.startswith("test_") for node in nodes
    )
    for node in nodes:
        if isinstance(node, ast.ClassDef) and node.name.startswith("Test"):
            total += sum(
                isinstance(method, functions) and method.name.startswith("test_")
                for method in node.body
            )
    return total


def is_test_file(path: str) -> bool:
    """Return whether a path's filename follows pytest test-file naming."""
    name = PurePosixPath(path).name
    return name.startswith("test_") or name.endswith("_test.py")


def line_category(path: str) -> str:
    """Classify a Python file path as test, package (src/), or other code."""
    parts = PurePosixPath(path).parts
    if "tests" in parts or is_test_file(path):
        return "test_lines"
    return "package_lines" if parts[0] == "src" else "other_lines"


def snapshot_counts(
    files: dict[str, str],
    sources: dict[str, str],
    test_cache: dict[str, int],
) -> dict[str, int]:
    """Count Python lines by category and test definitions for one commit."""
    counts = {
        "package_lines": 0,
        "test_lines": 0,
        "other_lines": 0,
        "test_count": 0,
    }
    for path, oid in files.items():
        source = sources[oid]
        counts[line_category(path)] += len(source.splitlines())
        if is_test_file(path):
            if oid not in test_cache:
                try:
                    test_cache[oid] = count_tests(source)
                except SyntaxError as error:
                    raise ValueError(
                        f"Cannot parse historical test {path} (blob {oid})"
                    ) from error
            counts["test_count"] += test_cache[oid]
    counts["total_lines"] = (
        counts["package_lines"] + counts["test_lines"] + counts["other_lines"]
    )
    return counts


def collect_history(root: str | Path, revision: str = "HEAD") -> pd.DataFrame:
    """Collect daily snapshots from one branch, ignoring uncommitted changes."""
    snapshots = [
        (commit_date, commit, python_files(root, commit))
        for commit_date, commit in daily_commits(root, revision)
    ]
    if not snapshots:
        raise ValueError("No commits found for the requested revision")
    sources = read_blobs(
        root, (oid for _, _, files in snapshots for oid in files.values())
    )
    test_cache: dict[str, int] = {}
    rows = [
        {
            "date": commit_date,
            "commit": commit,
            **snapshot_counts(files, sources, test_cache),
        }
        for commit_date, commit, files in snapshots
    ]
    frame = pd.DataFrame(rows, columns=list(HISTORY_COLUMNS))
    frame["date"] = pd.to_datetime(frame["date"], utc=True)
    return frame


def save_history(frame: pd.DataFrame, path: str | Path) -> Path:
    """Write a collected history DataFrame to CSV with ISO UTC date strings."""
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    out = frame.loc[:, list(HISTORY_COLUMNS)].copy()
    out["date"] = pd.to_datetime(out["date"], utc=True).dt.strftime("%Y-%m-%d")
    out.to_csv(destination, index=False)
    return destination


def load_history(path: str | Path) -> pd.DataFrame:
    """Load a saved code-history CSV snapshot with UTC datetime index column."""
    frame = pd.read_csv(path)
    missing = [col for col in HISTORY_COLUMNS if col not in frame.columns]
    if missing:
        raise ValueError(f"History CSV is missing required columns: {missing}")
    frame = frame.loc[:, list(HISTORY_COLUMNS)].copy()
    frame["date"] = pd.to_datetime(frame["date"], utc=True)
    return frame


def make_history_figure(
    frame: pd.DataFrame,
    variant: str = "color",
    title: str | None = None,
    figsize: tuple[float, float] = (9.0, 7.0),
) -> Figure:
    """Build the two-panel code-size and test-count history figure.

    Args:
        frame: Daily code-history DataFrame from ``collect_history`` or ``load_history``.
        variant: ``"color"`` for the web edition or ``"gray"`` for print.
        title: Optional overall figure title.
        figsize: Figure width and height in inches.
    """
    styles = _series_styles(variant)
    thousands = FuncFormatter(lambda value, _pos: f"{int(value):,}")

    figure, axes = plt.subplots(
        2, 1, figsize=figsize, sharex=True, layout="constrained"
    )

    for column, label in LINE_SERIES:
        axes[0].step(
            frame["date"],
            frame[column],
            where="post",
            label=label,
            **styles[column],
        )
    axes[0].set_title(
        "A.  Lines of Python code", loc="left", fontsize=13, fontweight="bold"
    )
    axes[0].set_ylabel("Lines of code", fontsize=12)
    axes[0].legend(loc="upper left", ncols=2, frameon=False, fontsize=10)

    axes[1].step(
        frame["date"],
        frame["test_count"],
        where="post",
        **styles["test_count"],
    )
    axes[1].set_title(
        "B.  Test definitions", loc="left", fontsize=13, fontweight="bold"
    )
    axes[1].set_ylabel("Number of tests", fontsize=12)
    dates = pd.to_datetime(frame["date"], utc=True)
    years = sorted(dates.dt.year.unique())
    if len(years) == 1:
        axes[1].set_xlabel(f"Commit date ({years[0]}, UTC)", fontsize=12)
        locator = mdates.AutoDateLocator(minticks=5, maxticks=9)
        axes[1].xaxis.set_major_locator(locator)
        axes[1].xaxis.set_major_formatter(
            FuncFormatter(
                lambda x, _pos: (
                    f"{mdates.num2date(x):%b} {mdates.num2date(x).day}"
                )
            )
        )
    else:
        axes[1].set_xlabel("Commit date (UTC)", fontsize=12)
        locator = mdates.AutoDateLocator()
        axes[1].xaxis.set_major_locator(locator)
        axes[1].xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator))

    for axis in axes:
        axis.set_ylim(bottom=0)
        axis.yaxis.set_major_formatter(thousands)
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", alpha=0.25, linewidth=0.6)
        axis.tick_params(axis="both", which="major", labelsize=10)

    if title:
        figure.suptitle(title, fontsize=15, fontweight="bold")

    return figure


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for refreshing a CSV snapshot from a local Git repository."""
    parser = argparse.ArgumentParser(
        description="Snapshot daily Python code and test history from a Git repo."
    )
    parser.add_argument("repo", type=Path, help="path to the source Git repository")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/boldtailor/code_history.csv"),
        help="destination CSV path",
    )
    parser.add_argument("--revision", default="HEAD", help="Git revision to inspect")
    args = parser.parse_args(argv)

    frame = collect_history(args.repo, revision=args.revision)
    saved = save_history(frame, args.output)
    print(f"Wrote {len(frame)} daily snapshots to {saved}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
