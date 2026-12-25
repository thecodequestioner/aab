"""Draws the infographic PNG (1920 x 1080 px) and SVG.

Run by the pipeline, or from the repository root:
    python infographics/sector-withdrawal-ranking/make.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

import textwrap  # noqa: E402

from aab.config import ANALYSES_DIR  # noqa: E402
from aab.infographics import load_infographic, read_summary  # noqa: E402

DARK = "#1F3864"    # dark blue for text and bars above 50%
ACCENT = "#C55A11"  # orange for the exception
GREY = "#404040"    # secondary text


def main() -> None:
    info = load_infographic(HERE)
    analysis_id = info.analyses[0]
    summary = read_summary(analysis_id)
    if summary["method"] != "ranking":
        raise SystemExit("This infographic expects a ranking analysis.")
    if info.config["claim"] == "no_clear_trend" and summary.get("significant_5pct"):
        raise SystemExit("The headline claims no clear trend, but the analysis finds a significant one.")

    table = ANALYSES_DIR / analysis_id / "outputs" / "table.csv"
    df = pd.read_csv(table).sort_values("value", ascending=True)
    over_half = int((df["value"] > 50).sum())
    if len(df) != 13 or over_half != 12:
        raise SystemExit(f"The headline says 12 of 13 countries; the data shows {over_half} of {len(df)}.")

    colours = [ACCENT if v <= 50 else DARK for v in df["value"]]

    fig, ax = plt.subplots(figsize=(19.2, 10.8), dpi=100)
    fig.subplots_adjust(left=0.2, right=0.93, top=0.72, bottom=0.14)

    bars = ax.barh(df["country_name"], df["value"], color=colours)
    ax.axvline(50, color=GREY, linestyle="--", linewidth=2)
    ax.text(50.8, len(df) - 0.3, "50%", fontsize=18, color=GREY)
    for bar, value in zip(bars, df["value"]):
        ax.text(value + 0.8, bar.get_y() + bar.get_height() / 2, f"{value:.1f}%",
                va="center", fontsize=20, color=DARK)

    ax.set_xlim(0, 110)
    ax.set_xticks([])
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", labelsize=22, labelcolor=DARK, length=0)

    fig.text(0.05, 0.96, "\n".join(textwrap.wrap(info.config["title"], 50)),
             fontsize=36, color=DARK, weight="bold", va="top", linespacing=1.2)
    fig.text(0.05, 0.84, "\n".join(textwrap.wrap(info.config["headline"], 85)),
             fontsize=24, color=DARK, va="top", linespacing=1.4)

    fig.text(0.05, 0.04,
             "\n".join(textwrap.wrap(
                 "Share of freshwater withdrawal used for agriculture, 2022. Orange: the Maldives, the only "
                 "country below 50%. Source: FAO AQUASTAT via World Bank WDI, CC BY 4.0.", 120)),
             fontsize=18, color=GREY, va="bottom")


    out = info.png("en")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=100)
    fig.savefig(info.svg("en"), format="svg", metadata={"Date": None})


if __name__ == "__main__":
    main()
