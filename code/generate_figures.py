"""generate the three paper figures"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle

BLACK = "#000000"
GRAY = "#444444"
BLUE = "#1F4E79"
RED = "#B22222"
WHITE = "#FFFFFF"
DPI = 300
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "paper" / "figures"

mpl.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["DejaVu Serif", "Times New Roman", "serif"],
        "axes.edgecolor": GRAY,
        "axes.linewidth": 0.7,
        "figure.facecolor": WHITE,
        "axes.facecolor": WHITE,
        "savefig.facecolor": WHITE,
        "xtick.color": GRAY,
        "ytick.color": GRAY,
        "hatch.linewidth": 0.45,
    }
)


def add_panel_letter(ax, label):
    ax.text(
        0.02,
        0.97,
        label,
        transform=ax.transAxes,
        ha="left",
        va="top",
        color=BLACK,
        fontsize=10,
        fontweight="bold",
    )


def plot_coverage(ax, effort, coverage, point_99):
    ax.plot(effort, coverage * 100.0, color=BLUE, linewidth=1.5)
    ax.set_xscale("log", base=10)
    ax.set_xlim(0.01, 20.0)
    ax.set_ylim(0, 100)
    ax.set_xlabel("Effort, n (log₁₀ units)")
    ax.set_ylabel("Coverage (%)")
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.grid(True, color=GRAY, alpha=0.18, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.axvline(point_99, color=RED, linestyle="--", linewidth=1.1)
    ax.scatter([point_99], [99], facecolor=WHITE, edgecolor=RED, linewidth=1.1, zorder=4)
    ax.annotate(
        "99% coverage",
        xy=(point_99, 99),
        xytext=(2.6, 76),
        color=RED,
        arrowprops={"arrowstyle": "->", "color": RED, "linewidth": 1.0},
    )
    add_panel_letter(ax, "(a)")


def plot_trajectory_space(ax, effort, failure_space):
    ax.plot(effort, failure_space, color=GRAY, linewidth=1.5)
    ax.set_xscale("log", base=10)
    ax.set_yscale("log", base=10)
    ax.set_xlim(0.01, 20.0)
    ax.set_xlabel("Effort, n (log₁₀ units)")
    ax.set_ylabel("Trajectory space S(n) (count, log scale)")
    ax.grid(True, which="major", color=GRAY, alpha=0.18, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.text(
        0.06,
        0.91,
        "Ω(bⁿ · kⁿ)",
        transform=ax.transAxes,
        ha="left",
        va="top",
        color=BLACK,
        fontsize=11,
    )
    add_panel_letter(ax, "(b)")


def make_figure1():
    effort = np.logspace(-2, np.log10(20.0), 500)
    coverage = 1.0 - np.exp(-0.35 * effort)
    failure_space = np.exp(0.55 * effort)
    point_99 = np.log(100.0) / 0.35
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2), facecolor=WHITE)
    plot_coverage(axes[0], effort, coverage, point_99)
    plot_trajectory_space(axes[1], effort, failure_space)
    fig.tight_layout(pad=1.2, w_pad=2.0)
    fig.savefig(OUTPUT_DIR / "figure1.png", dpi=DPI, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)


def draw_envelope_border(ax, left, right, bottom, top):
    ax.plot([left, 2.45], [top, top], color=BLACK, linewidth=1.0)
    ax.plot([5.85, right], [top, top], color=BLACK, linewidth=1.0)
    ax.plot([left, left], [bottom, top], color=BLACK, linewidth=1.0)
    ax.plot([right, right], [bottom, top], color=BLACK, linewidth=1.0)
    ax.plot([left, right], [bottom, bottom], color=BLACK, linewidth=1.0)
    ax.text(
        4.15,
        top,
        "Envelope E = ⟨T, B, W, R, F⟩",
        ha="center",
        va="center",
        color=BLUE,
        fontsize=9,
    )


def draw_architecture(ax, top):
    model = Rectangle((2.65, 2.55), 3.5, 1.35, facecolor=WHITE, edgecolor=BLACK, linewidth=0.9)
    tools = Rectangle((9.25, 2.8), 1.35, 0.8, facecolor=WHITE, edgecolor=BLACK, linewidth=0.9)
    ax.add_patch(model)
    ax.add_patch(tools)
    ax.text(4.4, 3.43, "Model M", ha="center", va="center", color=BLACK, fontsize=11)
    ax.text(4.4, 3.0, "Planning and action proposal", ha="center", va="center", color=GRAY, fontsize=9)
    ax.text(9.925, 3.2, "Tools", ha="center", va="center", color=BLACK, fontsize=10)
    ax.annotate(
        "",
        xy=(9.22, 3.2),
        xytext=(6.2, 3.2),
        arrowprops={"arrowstyle": "->", "color": BLACK, "linewidth": 1.0, "linestyle": "--"},
    )
    ax.text(7.65, 3.48, "proposed call", ha="center", va="bottom", color=GRAY, fontsize=8)
    ax.annotate(
        "",
        xy=(5.75, top),
        xytext=(4.65, 3.94),
        arrowprops={"arrowstyle": "->", "color": BLUE, "linewidth": 1.1},
    )
    ax.text(5.42, 4.92, "RM mediates actions", ha="left", va="center", color=BLUE, fontsize=8)
    ax.text(
        4.4,
        1.75,
        "BA contains M; alignment remains useful",
        ha="center",
        va="center",
        color=GRAY,
        fontsize=9,
    )


def draw_dimensions(ax):
    dimensions = [
        (1.4, 6.3, "T", "TTL", 1.4, 5.83),
        (7.1, 6.3, "B", "Budget", 7.1, 5.83),
        (8.0, 4.6, "W", "Whitelist", 7.15, 4.15),
        (6.2, 0.75, "R", "Reversibility", 6.2, 0.27),
        (0.6, 3.3, "F", "Info-flow", 1.48, 2.85),
    ]
    for x, y, letter, label, label_x, label_y in dimensions:
        ax.add_patch(Circle((x, y), 0.22, facecolor=WHITE, edgecolor=BLACK, linewidth=0.9, zorder=4))
        ax.text(x, y, letter, ha="center", va="center", color=BLUE, fontsize=9, zorder=5)
        ax.text(label_x, label_y, label, ha="center", va="center", color=BLUE, fontsize=8)


def make_figure2():
    fig, ax = plt.subplots(figsize=(7.2, 4.8), facecolor=WHITE)
    ax.set_facecolor(WHITE)
    ax.set_xlim(0, 11.1)
    ax.set_ylim(0, 7.1)
    ax.set_aspect("equal")
    ax.axis("off")
    left, right, bottom, top = 0.6, 8.0, 0.75, 6.3
    draw_envelope_border(ax, left, right, bottom, top)
    draw_architecture(ax, top)
    draw_dimensions(ax)
    fig.subplots_adjust(left=0.01, right=0.99, bottom=0.02, top=0.98)
    fig.savefig(OUTPUT_DIR / "figure2.png", dpi=DPI, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)


def draw_radar_axes(ax, categories, angles):
    ax.set_thetagrids(np.degrees(angles), categories, fontsize=8, color=GRAY)
    ax.tick_params(axis="x", pad=10)
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"], fontsize=7, color=GRAY)
    ax.set_rlabel_position(180)
    ax.grid(True, color=GRAY, alpha=0.2, linewidth=0.6)
    ax.spines["polar"].set_color(GRAY)
    ax.spines["polar"].set_linewidth(0.7)
    ax.text(
        0.02,
        0.98,
        "(a)",
        transform=ax.transAxes,
        ha="left",
        va="top",
        color=BLACK,
        fontsize=10,
        fontweight="bold",
    )


def add_radar_legend(fig):
    fig.text(0.5, 0.17, "Dashed = Unbounded autonomy", ha="center", color=GRAY, fontsize=9)
    fig.text(0.5, 0.115, "Solid = BA envelope", ha="center", color=BLUE, fontsize=9)
    fig.text(
        0.5,
        0.06,
        "Hatched = Blast radius (illustrative, not a data series)",
        ha="center",
        color=GRAY,
        fontsize=9,
    )


def make_figure3():
    categories = [
        "TTL\n(hours)",
        "Budget\n($)",
        "Tools\n(count)",
        "Reversibility\n(score 0–10)",
        "Info-flow\n(label levels 0–4)",
        "Oversight\n(reviews/week)",
    ]
    angles = np.linspace(0, 2 * np.pi, len(categories), endpoint=False)
    closed_angles = np.r_[angles, angles[0]]
    envelope = np.array([3.2, 2.8, 2.5, 3.8, 2.2, 4.0])
    closed_envelope = np.r_[envelope, envelope[0]]
    unbounded = np.full(len(categories), 10.0)
    closed_unbounded = np.r_[unbounded, unbounded[0]]
    fig = plt.figure(figsize=(7.2, 6.1), facecolor=WHITE)
    ax = fig.add_axes([0.13, 0.29, 0.74, 0.67], projection="polar")
    ax.set_facecolor(WHITE)
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    ax.fill_between(
        closed_angles,
        closed_envelope,
        closed_unbounded,
        facecolor=WHITE,
        edgecolor=GRAY,
        linewidth=0.4,
        hatch="/",
        alpha=0.14,
        zorder=1,
    )
    ax.plot(closed_angles, closed_unbounded, color=GRAY, linewidth=1.2, linestyle="--", zorder=3)
    ax.plot(closed_angles, closed_envelope, color=BLUE, linewidth=1.4, linestyle="-", zorder=4)
    draw_radar_axes(ax, categories, angles)
    add_radar_legend(fig)
    fig.savefig(OUTPUT_DIR / "figure3.png", dpi=DPI, bbox_inches="tight", facecolor=WHITE)
    plt.close(fig)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    make_figure1()
    make_figure2()
    make_figure3()
    for number in range(1, 4):
        path = OUTPUT_DIR / f"figure{number}.png"
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()
