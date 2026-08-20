"""Create BSPC manuscript figures from verified result tables.

The script deliberately has no demo-data path. If a required result file is missing
or contains only its header, the corresponding quantitative figure is exported as a
clearly labelled layout preview with no synthetic values.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np
import pandas as pd


BLUE = "#1F5A94"
TEAL = "#2A8C82"
ORANGE = "#D98132"
RED = "#B44C43"
INK = "#26323A"
MID = "#65727C"
LIGHT = "#E9EEF2"
PALE_BLUE = "#E8F1F8"
PALE_TEAL = "#E8F4F1"
PALE_ORANGE = "#FAF0E4"


def configure_style() -> None:
    mpl.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 7.0,
            "axes.labelsize": 7.0,
            "axes.titlesize": 8.0,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "legend.fontsize": 6.3,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.7,
            "xtick.major.width": 0.7,
            "ytick.major.width": 0.7,
            "lines.linewidth": 1.2,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "savefig.facecolor": "white",
        }
    )


def panel_label(ax: plt.Axes, label: str) -> None:
    ax.text(
        -0.08,
        1.04,
        label,
        transform=ax.transAxes,
        fontsize=9,
        fontweight="bold",
        va="bottom",
        ha="left",
        color=INK,
    )


def export_figure(fig: plt.Figure, output_dir: Path, stem: str) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_dir / f"{stem}.svg", bbox_inches="tight")
    fig.savefig(output_dir / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(output_dir / f"{stem}.tiff", dpi=600, bbox_inches="tight")
    fig.savefig(output_dir / f"{stem}.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def box(
    ax: plt.Axes,
    xy: tuple[float, float],
    width: float,
    height: float,
    title: str,
    body: str,
    facecolor: str,
    edgecolor: str,
) -> None:
    patch = FancyBboxPatch(
        xy,
        width,
        height,
        boxstyle="round,pad=0.012,rounding_size=0.018",
        linewidth=0.9,
        edgecolor=edgecolor,
        facecolor=facecolor,
    )
    ax.add_patch(patch)
    ax.text(
        xy[0] + width / 2,
        xy[1] + height * 0.70,
        title,
        ha="center",
        va="center",
        color=INK,
        fontsize=6.6,
        fontweight="bold",
    )
    ax.text(
        xy[0] + width / 2,
        xy[1] + height * 0.25,
        body,
        ha="center",
        va="center",
        color=MID,
        fontsize=5.4,
        linespacing=1.2,
    )


def arrow(
    ax: plt.Axes,
    start: tuple[float, float],
    end: tuple[float, float],
    color: str = MID,
    style: str = "-|>",
) -> None:
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle=style,
            mutation_scale=8,
            linewidth=0.9,
            color=color,
            shrinkA=1,
            shrinkB=1,
        )
    )


def make_framework(output_dir: Path) -> None:
    fig = plt.figure(figsize=(7.2, 5.15), constrained_layout=True)
    grid = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.05], wspace=0.16, hspace=0.18)

    ax = fig.add_subplot(grid[0, 0])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    panel_label(ax, "a")
    ax.set_title("ECG-referenced alert episodes", loc="left", fontweight="bold", pad=7)
    box(ax, (0.02, 0.56), 0.22, 0.26, "Wearable\nsignals", "PPG + ACC\ncontinuous time", PALE_BLUE, BLUE)
    box(ax, (0.39, 0.56), 0.22, 0.26, "Frozen\ndetector", "window score\nfixed threshold", PALE_BLUE, BLUE)
    box(ax, (0.76, 0.56), 0.22, 0.26, "Alert episode", "pre-registered\nwindow merging", PALE_BLUE, BLUE)
    arrow(ax, (0.25, 0.69), (0.38, 0.69), BLUE)
    arrow(ax, (0.62, 0.69), (0.75, 0.69), BLUE)
    box(ax, (0.39, 0.12), 0.22, 0.24, "ECG reference", "AF / non-AF /\nunadjudicable", PALE_TEAL, TEAL)
    arrow(ax, (0.87, 0.55), (0.62, 0.31), TEAL)
    ax.text(0.69, 0.37, "event label", color=TEAL, fontsize=5.7, rotation=-34)

    ax = fig.add_subplot(grid[0, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    panel_label(ax, "b")
    ax.set_title("Non-exclusive mechanism attribution", loc="left", fontweight="bold", pad=7)
    box(ax, (0.02, 0.58), 0.27, 0.23, "Episode\nrepresentation", "intervals + morphology\nquality + ACC + context", PALE_BLUE, BLUE)
    box(ax, (0.37, 0.58), 0.27, 0.23, "Attribution\nmodel", "calibrated multi-label\nprobabilities + abstention", PALE_TEAL, TEAL)
    arrow(ax, (0.30, 0.695), (0.36, 0.695), TEAL)
    labels = [
        ("Rhythm\nconfusion", 0.02, PALE_ORANGE, ORANGE),
        ("Motion /\nacquisition", 0.26, PALE_ORANGE, ORANGE),
        ("Perfusion /\npulse deficit", 0.50, PALE_ORANGE, ORANGE),
        ("Processing /\ncalibration", 0.74, PALE_ORANGE, ORANGE),
    ]
    for title, x, fc, ec in labels:
        box(ax, (x, 0.12), 0.21, 0.23, title, "overlap retained", fc, ec)
        arrow(ax, (0.505, 0.57), (x + 0.105, 0.36), ORANGE)
    ax.text(0.79, 0.74, "not a forced\nsingle cause", color=MID, fontsize=6.0, ha="center")

    ax = fig.add_subplot(grid[1, 0])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    panel_label(ax, "c")
    ax.set_title("Counterfactual and negative-control evidence", loc="left", fontweight="bold", pad=7)
    box(ax, (0.02, 0.58), 0.27, 0.25, "Observed\nepisode", "unaltered signal\nand detector score", PALE_BLUE, BLUE)
    box(ax, (0.37, 0.58), 0.27, 0.25, "Targeted\ntransform", "break candidate path\npreserve key confounders", PALE_ORANGE, ORANGE)
    box(ax, (0.71, 0.58), 0.27, 0.25, "Paired\nresponse", "score attenuation\n+ fidelity checks", PALE_TEAL, TEAL)
    arrow(ax, (0.30, 0.705), (0.36, 0.705), ORANGE)
    arrow(ax, (0.65, 0.705), (0.70, 0.705), TEAL)
    ax.plot([0.10, 0.90], [0.34, 0.34], color=LIGHT, linewidth=4, solid_capstyle="round")
    controls = ["ACC time-shift", "interval regularisation", "template replacement", "label permutation"]
    for i, label in enumerate(controls):
        x = 0.10 + i * 0.265
        ax.scatter(x, 0.34, s=22, facecolor="white", edgecolor=TEAL, linewidth=1.0, zorder=3)
        ax.text(x, 0.19, label.replace(" ", "\n", 1), ha="center", va="top", fontsize=5.6, color=MID)

    ax = fig.add_subplot(grid[1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    panel_label(ax, "d")
    ax.set_title("Reliability-constrained mitigation", loc="left", fontweight="bold", pad=7)
    box(ax, (0.03, 0.60), 0.27, 0.23, "Mechanism-aware\npolicy", "quality gate + rhythm\nconfusion + calibration", PALE_TEAL, TEAL)
    box(ax, (0.37, 0.60), 0.27, 0.23, "Primary\nendpoint", "false alerts / 24 h\nat fixed AF sensitivity", PALE_BLUE, BLUE)
    box(ax, (0.70, 0.60), 0.27, 0.23, "Safety\nendpoints", "coverage + rejected AF\nsubject-level harm", PALE_ORANGE, ORANGE)
    arrow(ax, (0.31, 0.715), (0.36, 0.715), TEAL)
    arrow(ax, (0.65, 0.715), (0.69, 0.715), ORANGE)
    ax.text(0.50, 0.33, "PPG remains a screening signal", ha="center", va="center", fontsize=7.2, fontweight="bold", color=INK)
    ax.text(0.50, 0.20, "All AF alerts require ECG confirmation", ha="center", va="center", fontsize=6.2, color=RED)
    ax.plot([0.18, 0.82], [0.13, 0.13], color=RED, linewidth=0.8)

    export_figure(fig, output_dir, "fig1_framework")


def read_verified_table(path: Path, required: Iterable[str]) -> pd.DataFrame | None:
    if not path.exists() or path.stat().st_size == 0:
        return None
    frame = pd.read_csv(path)
    missing = sorted(set(required) - set(frame.columns))
    if missing:
        raise ValueError(f"{path} is missing required columns: {', '.join(missing)}")
    if frame.empty:
        return None
    return frame


def awaiting_panel(ax: plt.Axes, title: str, xlabel: str = "") -> None:
    ax.set_title(title, loc="left", fontweight="bold", pad=6)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color("#CBD3D9")
        spine.set_linewidth(0.8)
    ax.axhline(0.5, color=LIGHT, linewidth=0.8)
    ax.axvline(0.5, color=LIGHT, linewidth=0.8)
    ax.text(0.5, 0.56, "AWAITING VERIFIED RESULT FILE", ha="center", va="center", color=RED, fontsize=7.0, fontweight="bold")
    ax.text(0.5, 0.42, "No synthetic values are plotted", ha="center", va="center", color=MID, fontsize=6.2)
    if xlabel:
        ax.set_xlabel(xlabel)


def make_attribution(output_dir: Path, results_dir: Path) -> None:
    required = {
        "mechanism",
        "attribution_proportion",
        "ci_low",
        "ci_high",
        "positive_effect",
        "positive_ci_low",
        "positive_ci_high",
        "control_effect",
        "control_ci_low",
        "control_ci_high",
        "n_episodes",
    }
    frame = read_verified_table(results_dir / "mechanism_attribution.csv", required)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0), constrained_layout=True)
    for label, ax in zip("ab", axes):
        panel_label(ax, label)

    if frame is None:
        awaiting_panel(axes[0], "Overlapping mechanism attribution", "Attribution proportion")
        awaiting_panel(axes[1], "Paired mechanism and negative-control effects", "Change in frozen AF score")
    else:
        frame = frame.copy()
        frame["mechanism"] = frame["mechanism"].astype(str)
        order = np.arange(len(frame))[::-1]
        axes[0].errorbar(
            frame["attribution_proportion"],
            order,
            xerr=np.vstack(
                [
                    frame["attribution_proportion"] - frame["ci_low"],
                    frame["ci_high"] - frame["attribution_proportion"],
                ]
            ),
            fmt="o",
            color=BLUE,
            ecolor=BLUE,
            capsize=2,
            markersize=4,
        )
        axes[0].set_yticks(order, frame["mechanism"])
        axes[0].set_xlim(left=0)
        axes[0].set_xlabel("Attribution proportion (95% CI)")
        axes[0].set_title("Overlapping mechanism attribution", loc="left", fontweight="bold", pad=6)
        axes[0].grid(axis="x", color=LIGHT, linewidth=0.7)

        y = np.arange(len(frame))[::-1]
        offsets = [-0.12, 0.12]
        specs = [
            ("positive_effect", "positive_ci_low", "positive_ci_high", "Candidate-mechanism contrast", ORANGE),
            ("control_effect", "control_ci_low", "control_ci_high", "Negative control", TEAL),
        ]
        for offset, (mean, low, high, label, color) in zip(offsets, specs):
            axes[1].errorbar(
                frame[mean],
                y + offset,
                xerr=np.vstack([frame[mean] - frame[low], frame[high] - frame[mean]]),
                fmt="o",
                color=color,
                ecolor=color,
                capsize=2,
                markersize=3.8,
                label=label,
            )
        axes[1].axvline(0, color=INK, linewidth=0.8)
        axes[1].set_yticks(y, frame["mechanism"])
        axes[1].set_xlabel("Change in frozen AF score (95% CI)")
        axes[1].set_title("Paired mechanism and negative-control effects", loc="left", fontweight="bold", pad=6)
        axes[1].grid(axis="x", color=LIGHT, linewidth=0.7)
        axes[1].legend(frameon=False, loc="best")

    export_figure(fig, output_dir, "fig2_attribution")


def make_mitigation(output_dir: Path, results_dir: Path) -> None:
    required = {
        "method",
        "af_event_sensitivity",
        "false_alerts_24h",
        "far_ci_low",
        "far_ci_high",
        "coverage",
        "rejected_af_fraction",
        "harmed_subject_fraction",
    }
    frame = read_verified_table(results_dir / "mitigation.csv", required)
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.55), constrained_layout=True)
    for label, ax in zip("abc", axes):
        panel_label(ax, label)

    if frame is None:
        awaiting_panel(axes[0], "Fixed-sensitivity operating points", "AF event sensitivity")
        awaiting_panel(axes[1], "False-alert burden", "False alerts per 24 h")
        awaiting_panel(axes[2], "Safety and coverage", "Proportion")
    else:
        frame = frame.copy()
        frame["method"] = frame["method"].astype(str)
        colors = [TEAL if "mechanism" in value.lower() or "proposed" in value.lower() else MID for value in frame["method"]]
        axes[0].scatter(frame["af_event_sensitivity"], frame["false_alerts_24h"], c=colors, s=32, edgecolor="white", linewidth=0.6)
        for _, row in frame.iterrows():
            axes[0].annotate(str(row["method"]), (row["af_event_sensitivity"], row["false_alerts_24h"]), xytext=(3, 3), textcoords="offset points", fontsize=5.7)
        axes[0].set_xlabel("AF event sensitivity")
        axes[0].set_ylabel("False alerts per 24 h")
        axes[0].set_title("Fixed-sensitivity operating points", loc="left", fontweight="bold", pad=6)
        axes[0].grid(color=LIGHT, linewidth=0.7)

        order = np.arange(len(frame))[::-1]
        axes[1].errorbar(
            frame["false_alerts_24h"],
            order,
            xerr=np.vstack([frame["false_alerts_24h"] - frame["far_ci_low"], frame["far_ci_high"] - frame["false_alerts_24h"]]),
            fmt="none",
            ecolor=MID,
            capsize=2,
            linewidth=1.0,
        )
        axes[1].scatter(frame["false_alerts_24h"], order, c=colors, s=28, zorder=3)
        axes[1].set_yticks(order, frame["method"])
        axes[1].set_xlabel("False alerts per 24 h (95% CI)")
        axes[1].set_title("False-alert burden", loc="left", fontweight="bold", pad=6)
        axes[1].grid(axis="x", color=LIGHT, linewidth=0.7)

        x = np.arange(len(frame))
        width = 0.24
        axes[2].bar(x - width, frame["coverage"], width, color=BLUE, label="Coverage")
        axes[2].bar(x, frame["rejected_af_fraction"], width, color=ORANGE, label="Rejected AF")
        axes[2].bar(x + width, frame["harmed_subject_fraction"], width, color=RED, label="Harmed subjects")
        axes[2].set_xticks(x, frame["method"], rotation=35, ha="right")
        axes[2].set_ylim(0, 1)
        axes[2].set_ylabel("Proportion")
        axes[2].set_title("Safety and coverage", loc="left", fontweight="bold", pad=6)
        axes[2].grid(axis="y", color=LIGHT, linewidth=0.7)
        axes[2].legend(frameon=False, loc="best")

    export_figure(fig, output_dir, "fig3_mitigation")


def make_robustness(output_dir: Path, results_dir: Path) -> None:
    required = {"dataset", "detector", "far_reduction", "ci_low", "ci_high"}
    frame = read_verified_table(results_dir / "robustness.csv", required)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), constrained_layout=True)
    for label, ax in zip("ab", axes):
        panel_label(ax, label)

    if frame is None:
        awaiting_panel(axes[0], "Cross-dataset robustness", "False-alert-rate reduction")
        awaiting_panel(axes[1], "Cross-detector consistency", "False-alert-rate reduction")
    else:
        frame = frame.copy()
        datasets = list(dict.fromkeys(frame["dataset"].astype(str)))
        detectors = list(dict.fromkeys(frame["detector"].astype(str)))
        x = np.arange(len(datasets))
        width = 0.75 / max(1, len(detectors))
        for i, detector in enumerate(detectors):
            sub = frame[frame["detector"].astype(str) == detector].set_index(frame[frame["detector"].astype(str) == detector]["dataset"].astype(str)).reindex(datasets)
            positions = x + (i - (len(detectors) - 1) / 2) * width
            axes[0].bar(positions, sub["far_reduction"], width=width * 0.9, label=detector, color=[BLUE, TEAL, ORANGE, MID][i % 4])
        axes[0].axhline(0, color=INK, linewidth=0.8)
        axes[0].set_xticks(x, datasets, rotation=25, ha="right")
        axes[0].set_ylabel("False-alert-rate reduction")
        axes[0].set_title("Cross-dataset robustness", loc="left", fontweight="bold", pad=6)
        axes[0].legend(frameon=False)
        axes[0].grid(axis="y", color=LIGHT, linewidth=0.7)

        summary = frame.groupby("detector", as_index=False)["far_reduction"].mean().sort_values("far_reduction")
        y = np.arange(len(summary))
        axes[1].barh(y, summary["far_reduction"], color=TEAL)
        axes[1].set_yticks(y, summary["detector"])
        axes[1].axvline(0, color=INK, linewidth=0.8)
        axes[1].set_xlabel("Mean false-alert-rate reduction")
        axes[1].set_title("Cross-detector consistency", loc="left", fontweight="bold", pad=6)
        axes[1].grid(axis="x", color=LIGHT, linewidth=0.7)

    export_figure(fig, output_dir, "fig4_robustness")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("manuscript_bspc"))
    parser.add_argument("--results-dir", type=Path, default=Path("results"))
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    configure_style()
    make_framework(args.output_dir)
    make_attribution(args.output_dir, args.results_dir)
    make_mitigation(args.output_dir, args.results_dir)
    make_robustness(args.output_dir, args.results_dir)
    print(f"Exported BSPC figures to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
