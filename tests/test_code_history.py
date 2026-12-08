"""Unit tests for bettercode.code_history."""

import os
import subprocess

import matplotlib

matplotlib.use("Agg")
from matplotlib.colors import to_rgb
import matplotlib.pyplot as plt
import pandas as pd
import pytest

from bettercode.code_history import (
    HISTORY_COLUMNS,
    collect_history,
    count_tests,
    is_test_file,
    line_category,
    load_history,
    make_history_figure,
    save_history,
    snapshot_counts,
)
from bettercode.utils import save_fig_variants


def _commit_files(repo, files, timestamp, message):
    """Write files in repo, stage them, and commit at a fixed UTC timestamp."""
    for rel_path, content in files.items():
        target = repo / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "Test User",
        "GIT_AUTHOR_EMAIL": "test@example.com",
        "GIT_COMMITTER_NAME": "Test User",
        "GIT_COMMITTER_EMAIL": "test@example.com",
        "GIT_AUTHOR_DATE": f"{timestamp} +0000",
        "GIT_COMMITTER_DATE": f"{timestamp} +0000",
    }
    subprocess.run(["git", "add", "."], cwd=repo, check=True, capture_output=True)
    subprocess.run(
        ["git", "commit", "-m", message],
        cwd=repo,
        env=env,
        check=True,
        capture_output=True,
    )


@pytest.fixture
def sample_repo(tmp_path):
    """Create a small Git repository spanning two UTC days."""
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init"], cwd=repo, check=True, capture_output=True)

    # Day 1, commit 1 (superseded by commit 2 on the same UTC date)
    _commit_files(
        repo,
        {"src/pkg/core.py": "x = 1\n"},
        timestamp="2026-08-07 10:00:00",
        message="initial",
    )
    # Day 1, commit 2
    _commit_files(
        repo,
        {
            "src/pkg/core.py": "x = 1\ny = 2\n",
            "tests/test_core.py": "def test_a():\n    assert True\n",
        },
        timestamp="2026-08-07 18:00:00",
        message="add first test",
    )
    # Day 2: add script, async test, Test class, and a symlink (which must be ignored)
    (repo / "link.py").symlink_to("src/pkg/core.py")
    _commit_files(
        repo,
        {
            "scripts/run.py": "print('hi')\nprint('bye')\nprint('!')\n",
            "tests/test_core.py": (
                "def test_a():\n"
                "    assert True\n\n"
                "async def test_b():\n"
                "    assert True\n\n"
                "class TestSuite:\n"
                "    def test_c(self):\n"
                "        assert True\n"
            ),
        },
        timestamp="2026-08-08 12:00:00",
        message="expand code and tests",
    )
    # Uncommitted edit that must not affect collect_history
    (repo / "src/pkg/core.py").write_text("x = 1\n" * 50)
    return repo


@pytest.fixture
def sample_history():
    """Minimal multi-day code-history DataFrame for plotting and I/O tests."""
    return pd.DataFrame(
        {
            "date": pd.to_datetime(["2026-08-07", "2026-08-08", "2026-08-10"], utc=True),
            "commit": ["aaa", "bbb", "ccc"],
            "package_lines": [100, 350, 600],
            "test_lines": [80, 420, 900],
            "other_lines": [0, 50, 120],
            "total_lines": [180, 820, 1620],
            "test_count": [5, 25, 60],
        }
    )


def test_count_tests():
    """Counts top-level test_* defs and direct test_* methods in Test* classes."""
    source = """
def helper():
    def test_nested():
        pass

def test_one():
    pass

async def test_two():
    pass

class Helper:
    def test_ignored(self):
        pass

class TestFeature:
    def setup(self):
        pass

    def test_three(self):
        pass

    async def test_four(self):
        pass
"""
    assert count_tests(source) == 4


def test_path_classification():
    """Distinguishes package, test, and other Python paths."""
    assert is_test_file("tests/test_alpha.py")
    assert is_test_file("pkg/alpha_test.py")
    assert not is_test_file("src/pkg/alpha.py")

    assert line_category("src/pkg/alpha.py") == "package_lines"
    assert line_category("tests/helpers.py") == "test_lines"
    assert line_category("src/pkg/test_inline.py") == "test_lines"
    assert line_category("scripts/build.py") == "other_lines"


def test_collect_history_daily_snapshots(sample_repo):
    """Collects the last commit per UTC day, excludes symlinks and dirty edits."""
    frame = collect_history(sample_repo)
    assert list(frame.columns) == list(HISTORY_COLUMNS)
    assert len(frame) == 2

    day1, day2 = frame.iloc[0], frame.iloc[1]
    assert day1["date"].strftime("%Y-%m-%d") == "2026-08-07"
    assert day1["package_lines"] == 2
    assert day1["test_lines"] == 2
    assert day1["other_lines"] == 0
    assert day1["total_lines"] == 4
    assert day1["test_count"] == 1

    assert day2["date"].strftime("%Y-%m-%d") == "2026-08-08"
    assert day2["package_lines"] == 2
    assert day2["test_lines"] == 9
    assert day2["other_lines"] == 3
    assert day2["total_lines"] == 14
    assert day2["test_count"] == 3


def test_snapshot_counts_syntax_error():
    """Raises ValueError with path and blob ID when a test file has invalid syntax."""
    with pytest.raises(ValueError, match="test_broken.py"):
        snapshot_counts(
            {"tests/test_broken.py": "deadbeef"},
            {"deadbeef": "def test_bad(:\n"},
            {},
        )


def test_history_csv_roundtrip(sample_history, tmp_path):
    """CSV round-trip preserves columns, integer counts, and UTC timestamps."""
    csv_path = save_history(sample_history, tmp_path / "nested" / "history.csv")
    reloaded = load_history(csv_path)

    pd.testing.assert_frame_equal(reloaded, sample_history)


def test_load_history_rejects_missing_columns(tmp_path):
    """Raises ValueError when a CSV lacks required columns."""
    bad_csv = tmp_path / "bad.csv"
    bad_csv.write_text("date,commit\n2026-08-07,abc\n")
    with pytest.raises(ValueError, match="missing required columns"):
        load_history(bad_csv)


def test_make_history_figure_variants(sample_history):
    """Produces two panels; gray variant uses achromatic colors and distinct linestyles."""
    color_fig = make_history_figure(sample_history, variant="color")
    assert len(color_fig.axes) == 2
    assert len(color_fig.axes[0].lines) == 4
    assert len(color_fig.axes[1].lines) == 1
    assert color_fig.axes[1].get_xlabel() == "Commit date (2026, UTC)"
    plt.close(color_fig)

    gray_fig = make_history_figure(sample_history, variant="gray")
    top_lines = gray_fig.axes[0].lines
    assert len({line.get_linestyle() for line in top_lines}) == 4
    for axis in gray_fig.axes:
        for line in axis.lines:
            r, g, b = to_rgb(line.get_color())
            assert r == g == b
    plt.close(gray_fig)


def test_make_history_figure_multiyear_axis(sample_history):
    """Uses year-agnostic axis label when snapshots span multiple calendar years."""
    multiyear = sample_history.copy()
    multiyear["date"] = pd.to_datetime(
        ["2025-11-01", "2026-01-15", "2026-03-01"], utc=True
    )
    fig = make_history_figure(multiyear, variant="color")
    assert fig.axes[1].get_xlabel() == "Commit date (UTC)"
    plt.close(fig)


def test_save_fig_variants_with_history_figure(sample_history, tmp_path):
    """Integrates with save_fig_variants to emit color pdf+svg and gray pdf."""
    image_dir = tmp_path / "latex" / "figures"
    save_fig_variants(
        lambda variant: make_history_figure(sample_history, variant=variant),
        "code_history",
        5,
        image_dir,
    )
    assert (image_dir / "05" / "code_history.pdf").exists()
    assert (image_dir / "05" / "code_history.svg").exists()
    assert (tmp_path / "latex" / "gray" / "figures" / "05" / "code_history.pdf").exists()
