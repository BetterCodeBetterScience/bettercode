"""Convert figure PDFs to web images and rewrite \\includegraphics references."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

MAX_SVG_BYTES = 10 * 1024 * 1024

_INCLUDE = re.compile(
    r"\\includegraphics(?:\[(?P<opts>[^\]]*)\])?\{(?P<path>[^}]*)\}"
)


def svg_name(pdf_relpath: str) -> str:
    """Map a .pdf figure path to its .svg sibling path."""
    return re.sub(r"\.pdf$", ".svg", pdf_relpath)


def png_name(pdf_relpath: str) -> str:
    """Map a .pdf figure path to its .png sibling path."""
    return re.sub(r"\.pdf$", ".png", pdf_relpath)


def rewrite_includegraphics(tex: str) -> tuple[str, list[str]]:
    """Rewrite includegraphics PDF paths to SVG; return (text, pdf paths)."""
    pdfs: list[str] = []

    def _repl(match: re.Match[str]) -> str:
        path = match.group("path")
        if not path.endswith(".pdf"):
            return match.group(0)
        pdfs.append(path)
        opts = match.group("opts")
        opts_str = f"[{opts}]" if opts is not None else ""
        return f"\\includegraphics{opts_str}{{{svg_name(path)}}}"

    return _INCLUDE.sub(_repl, tex), pdfs


def convert_pdf_to_svg(pdf_path: Path, out_svg: Path) -> None:
    """Convert a single PDF figure to SVG using pdftocairo."""
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["pdftocairo", "-svg", str(pdf_path), str(out_svg)],
        check=True,
    )


def convert_pdf_to_png(pdf_path: Path, out_png: Path) -> None:
    """Render a single-page PDF to PNG at 300 DPI using pdftocairo."""
    out_png.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "pdftocairo", "-png", "-singlefile", "-r", "300",
            str(pdf_path), str(out_png.with_suffix("")),
        ],
        check=True,
    )


def emit_figure(
    pdf_relpath: str,
    src_dir: Path,
    out_dir: Path,
    max_svg_bytes: int = MAX_SVG_BYTES,
) -> str:
    """Emit a native or converted SVG, falling back to PNG above the size limit.

    Returns "copied", "converted", or "rasterized".
    """
    rel_svg = svg_name(pdf_relpath)
    out_svg = out_dir / rel_svg
    native_svg = src_dir / rel_svg
    out_svg.parent.mkdir(parents=True, exist_ok=True)
    if native_svg.exists():
        shutil.copy(native_svg, out_svg)
        method = "copied"
    else:
        convert_pdf_to_svg(src_dir / pdf_relpath, out_svg)
        method = "converted"
    if out_svg.exists() and out_svg.stat().st_size > max_svg_bytes:
        convert_pdf_to_png(src_dir / pdf_relpath, out_dir / png_name(pdf_relpath))
        out_svg.unlink()
        return "rasterized"
    return method
