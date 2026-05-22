from __future__ import annotations

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt


FIG_ROOT = Path(__file__).resolve().parent


def set_publication_style() -> None:
    matplotlib.rcParams.update(
        {
            "font.size": 10,
            "font.family": "serif",
            "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
            "axes.labelsize": 10,
            "axes.titlesize": 11,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 8.5,
            "figure.dpi": 300,
            "savefig.dpi": 300,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.05,
            "axes.grid": False,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "mathtext.fontset": "stix",
        }
    )


def get_colors() -> dict[str, str]:
    return {
        "b0": "#4E79A7",
        "b1": "#E15759",
        "b2": "#76B7B2",
        "utility": "#1F77B4",
        "regret": "#D62728",
        "neutral": "#808080",
        "oracle": "#59A14F",
        "unified": "#9C755F",
    }


def save_fig(fig: plt.Figure, output_dir: Path, stem: str) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = output_dir / f"{stem}.pdf"
    png_path = output_dir / f"{stem}.png"
    fig.savefig(pdf_path)
    fig.savefig(png_path)
    return pdf_path, png_path
