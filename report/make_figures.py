import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, PathPatch
from matplotlib.path import Path as MPath

HERE = Path(__file__).resolve().parent
DEV = HERE.parent / "research" / "fa3" / "eval" / "results" / "fa3-dev"
SPLIT = HERE.parent / "poster" / "data" / "plan_split.json"
FIG = HERE / "figures"

BASE, FA3 = "#2a78d6", "#eb6834"
INK, INK2, MUTED, GRID, AXIS = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
W = 6.5
CELLS = ["G-single", "G-scaffold", "S-scaffold", "Gs-scaffold", "S-single"]
FAMS = [("qwen35", "Qwen3.5"), ("llama32", "Llama 3.2"), ("gemma4", "Gemma 4")]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.titlesize": 7.5, "axes.labelsize": 7.5, "xtick.labelsize": 7, "ytick.labelsize": 7,
                     "legend.fontsize": 7, "pdf.fonttype": 42, "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "xtick.color": MUTED, "ytick.color": MUTED,
                     "xtick.labelcolor": INK2, "ytick.labelcolor": INK2, "axes.labelcolor": INK2, "text.color": INK})


def load(name):
    return json.loads((DEV / name).read_text(encoding="utf-8"))


def frame(ax, grid="y"):
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis=grid, color=GRID, linewidth=0.6)
    ax.tick_params(length=0, pad=2)


def bars(ax, xs, hs, w, color):
    ax.figure.canvas.draw()
    r = 1.6 * ax.figure.dpi / 72
    (x0, y0), (x1, y1) = ax.transData.inverted().transform([(0, 0), (r, r)])
    rx, ry = x1 - x0, y1 - y0
    for x, h in zip(xs, hs):
        a, b, t = x - w / 2, x + w / 2, min(ry, h)
        v = [(a, 0), (a, h - t), (a, h), (a + rx, h), (b - rx, h), (b, h), (b, h - t), (b, 0), (a, 0)]
        c = [MPath.MOVETO, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CLOSEPOLY]
        ax.add_patch(PathPatch(MPath(v, c), facecolor=color, edgecolor="none", zorder=2))


def head(fig, text, handles, ncol, x=0.008, **kw):
    h = fig.get_figheight()
    fig.text(x, 1 - 0.03 / h, text, ha="left", va="top", fontsize=8.5, fontweight="bold")
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(x - 0.006, 1 - 0.15 / h), ncol=ncol, frameon=False, handletextpad=0.4, borderaxespad=0, **kw)


def scoreboard():
    d = load("compare_all.json")
    cells, levels = d["primary"]["cells"], d["levels"]
    short = ["G-\nsingle", "G-\nscaf.", "S-\nscaf.", "Gs-\nscaf.", "S-\nsingle"]
    sizes = ["4B | 2B, 2B, 0.8B", "3B | 1B x 3", "E4B | E2B x 3"]
    step = 5.7
    fig, ax = plt.subplots(figsize=(W, 2.3))
    fig.subplots_adjust(left=0.062, right=0.99, top=0.79, bottom=0.205)
    frame(ax)
    ax.set_xlim(-0.6, 2 * step + 4.6)
    ax.set_ylim(0, 100)
    ax.set_xticks([step * f + i for f in range(3) for i in range(5)], short * 3)
    for f, ((_, label), size) in enumerate(zip(FAMS, sizes)):
        ax.text(step * f + 2, -0.235, f"{label}  ({size})", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7.5, color=INK)
    for x in (step - 0.85, 2 * step - 0.85):
        ax.axvline(x, color=GRID, linewidth=0.6)
    for off, tier, color in ((-0.19, "", BASE), (0.19, "-fa3", FA3)):
        ks = [f"{fam}:{c}{tier}" for fam, _ in FAMS for c in CELLS]
        xs = [step * f + i + off for f in range(3) for i in range(5)]
        bars(ax, xs, [100 * cells[k]["mean_rate"] for k in ks], 0.34, color)
        ax.vlines(xs, [100 * cells[k]["ci95"][0] for k in ks], [100 * cells[k]["ci95"][1] for k in ks], color=INK, linewidth=0.8, zorder=3)
        for x, k in zip(xs, ks):
            if levels[k] == "floor":
                ax.text(x, 100 * cells[k]["ci95"][1] + 2, "f", ha="center", va="bottom", fontsize=7, color=INK2, style="italic")
    ax.set_ylabel("Workflow pass rate (%)")
    h = [Patch(color=BASE, label="Base (untrained)"), Patch(color=FA3, label="Fine-tuned (FA3 v1)"), Line2D([], [], color=INK, linewidth=0.8, label="95% CI over specs"),
         Line2D([], [], linestyle="none", marker="$f$", color=INK2, markersize=5, label="cell at the floor")]
    head(fig, "Functional accuracy on the 35 development specifications: untrained against fine-tuned", h, 4, handlelength=1.3, columnspacing=1.6)
    fig.savefig(FIG / "scoreboard.pdf")
    plt.close(fig)


def pair(name, a, b, pre=""):
    return next(p for p in load(name)["primary"]["pairs"] if p["a"] == pre + a and p["b"] == pre + b)


def forest():
    s1, s2 = ("S-scaffold-fa3", "Gs-scaffold-fa3"), ("S-scaffold-fa3s2", "Gs-scaffold-fa3s2")
    same = pair("compare_gemma4_seeds.json", "S-scaffold", "Gs-scaffold")
    rows = [("Qwen3.5, seed 1234", pair("compare_qwen35_seeds.json", *s1), "first"), ("Qwen3.5, seed 4321", pair("compare_qwen35_seeds.json", *s2), "second"),
            ("Qwen3.5, pooled", pair("compare_qwen35_pooled.json", *s1), "pooled"), None,
            ("Llama 3.2, seed 1234 (both arms at the floor)", pair("compare_all.json", *s1, "llama32:"), "na"), None,
            ("Gemma 4, seed 1234", pair("compare_gemma4_seeds.json", *s1), "first"), ("Gemma 4, seed 4321 (post-hoc)", pair("compare_gemma4_seeds.json", *s2), "second"),
            ("Gemma 4, pooled (post-hoc)", pair("compare_gemma4_pooled.json", *s1), "pooled"), None, ("Gemma 4 base: identical weights in both arms", same, "na")]
    fig, ax = plt.subplots(figsize=(W, 2.1))
    fig.subplots_adjust(left=0.415, right=0.80, top=0.70, bottom=0.175)
    frame(ax, "x")
    ax.spines["left"].set_visible(False)
    ax.axvspan(100 * same["ci95"][0], 100 * same["ci95"][1], color=MUTED, alpha=0.13, linewidth=0, zorder=0)
    ax.axvline(0, color=INK2, linewidth=0.8, zorder=1)
    style = {"first": ("o", BASE, BASE), "second": ("o", "#ffffff", BASE), "pooled": ("D", BASE, BASE), "na": ("o", MUTED, MUTED)}
    y, ticks = 0, []
    for row in rows:
        if row is None:
            y -= 0.5
            continue
        name, p, kind = row
        m, (lo, hi) = 100 * p["mean_diff"], [100 * v for v in p["ci95"]]
        marker, face, color = style[kind]
        ax.hlines(y, lo, hi, color=color, linewidth=1.5, zorder=2)
        ax.plot([m], [y], marker=marker, markersize=5.5, markerfacecolor=face, markeredgecolor=color, markeredgewidth=1.2, linestyle="none", zorder=3)
        ax.text(1.03, y, f"{m:+.1f}  [{lo:+.1f}, {hi:+.1f}]", transform=ax.get_yaxis_transform(), va="center", ha="left", fontsize=7.5)
        ticks.append((y, name))
        y -= 1
    ax.set_ylim(y + 0.4, 0.7)
    ax.set_xlim(-16, 22)
    ax.set_yticks([t for t, _ in ticks], [n for _, n in ticks])
    ax.set_xlabel("S-scaffold minus Gs-scaffold, percentage points")
    ax.text(1.03, 1.02, "points [95% CI]", transform=ax.transAxes, va="bottom", ha="left", fontsize=7, color=INK2)
    h = [Line2D([], [], marker="o", color=BASE, markerfacecolor=BASE, markersize=5, linewidth=1.5, label="first training seed (decision rule)"),
         Line2D([], [], marker="o", color=BASE, markerfacecolor="#ffffff", markeredgewidth=1.2, markersize=5, linewidth=1.5, label="second training seed"),
         Line2D([], [], marker="D", color=BASE, markerfacecolor=BASE, markersize=4.5, linewidth=1.5, label="both seeds pooled"),
         Line2D([], [], marker="o", color=MUTED, markerfacecolor=MUTED, markersize=5, linewidth=1.5, label="not a test of specialization"),
         Patch(color=MUTED, alpha=0.13, label="noise band (identical weights)")]
    head(fig, "Primary contrast: three role specialists against one small model in all roles", h, 3, handlelength=1.6, columnspacing=1.5, labelspacing=0.25)
    fig.savefig(FIG / "forest.pdf")
    plt.close(fig)


def planner():
    pipe = load("compare_all.json")["pipeline"]
    split = json.loads(SPLIT.read_text(encoding="utf-8"))
    names = ["G-scaffold", "Gs-scaffold", "S-scaffold"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(W, 2.15), gridspec_kw={"width_ratios": [0.95, 1.0]})
    fig.subplots_adjust(left=0.062, right=0.99, top=0.72, bottom=0.19, wspace=0.36)
    frame(a)
    a.set_xlim(-0.6, 8.6)
    a.set_ylim(0, 70)
    a.set_xticks(range(9), ["G", "Gs", "S"] * 3)
    for f, (_, label) in enumerate(FAMS):
        a.text(3 * f + 1, -0.19, label, transform=a.get_xaxis_transform(), ha="center", va="top", fontsize=7, color=INK2)
    for off, tier, color in ((-0.19, "", BASE), (0.19, "-fa3", FA3)):
        ks = [f"{fam}:{c}{tier}" for fam, _ in FAMS for c in names]
        bars(a, [i + off for i in range(9)], [100 * pipe[k]["planner_fallback"] / pipe[k]["runs"] for k in ks], 0.34, color)
    for x in (2.5, 5.5):
        a.axvline(x, color=GRID, linewidth=0.6)
    a.set_ylabel("Apps on the default plan (%)")
    a.set_title("Share of apps that lost the plan", loc="left", pad=4)
    frame(b, "x")
    b.spines["left"].set_visible(False)
    groups = [("Qwen3.5", "dev-qwen35-fa3-colab", names), ("Gemma 4", "dev-gemma4-fa3-colab", names), ("Gemma 4, seed 2 (post-hoc)", "dev-gemma4-fa3s2-colab", names[1:])]
    y, ys, labels = 0, [], []
    for name, run, cs in groups:
        b.text(0.8, y, name, ha="left", va="center", fontsize=7, fontweight="bold")
        y -= 1
        for c in cs:
            o, dft = 100 * split[f"{run}|{c}"]["own"][1], 100 * split[f"{run}|{c}"]["default"][1]
            b.hlines(y, min(o, dft), max(o, dft), color=AXIS, linewidth=1.6, zorder=1)
            b.plot([o], [y], marker="o", markersize=6, markerfacecolor=FA3, markeredgecolor="#ffffff", markeredgewidth=1, linestyle="none", zorder=3)
            b.plot([dft], [y], marker="o", markersize=6, markerfacecolor=INK2, markeredgecolor="#ffffff", markeredgewidth=1, linestyle="none", zorder=3)
            ys.append(y)
            labels.append(c)
            y -= 1
        y -= 0.3
    b.set_yticks(ys, labels)
    b.set_ylim(ys[-1] - 0.7, 0.6)
    b.set_xlim(0, 60)
    b.set_xlabel("Workflow pass rate (%)")
    b.set_title("Pass rate by the plan an app ran on", loc="left", pad=4, x=-0.27)
    h = [Patch(color=BASE, label="Base (untrained)"), Patch(color=FA3, label="Fine-tuned (FA3 v1)"),
         Line2D([], [], marker="o", linestyle="none", markerfacecolor=FA3, markeredgecolor="#ffffff", markersize=6.5, label="apps on a fine-tuned plan"),
         Line2D([], [], marker="o", linestyle="none", markerfacecolor=INK2, markeredgecolor="#ffffff", markersize=6.5, label="apps on the pipeline's default plan")]
    head(fig, "Diagnosis: the planner targets of dataset v1", h, 4, handlelength=1.2, columnspacing=1.2)
    fig.savefig(FIG / "planner.pdf")
    plt.close(fig)


def efficiency():
    d = load("compare_all.json")
    cells, cost = d["primary"]["cells"], d["cost"]
    fig, axes = plt.subplots(1, 3, figsize=(W, 1.62), sharey=True, sharex=True)
    fig.subplots_adjust(left=0.062, right=0.99, top=0.66, bottom=0.235, wspace=0.07)
    marks = dict(zip(CELLS, ["o", "s", "^", "D", "v"]))
    for ax, (fam, label) in zip(axes, FAMS):
        frame(ax, "both")
        ax.set_xlim(0, 105)
        ax.set_ylim(0, 80)
        ax.set_yticks([0, 20, 40, 60, 80])
        ax.set_title(label, pad=3)
        for c in CELLS:
            k = f"{fam}:{c}-fa3"
            ax.plot([cost[k]["wall_s"]], [100 * cells[k]["mean_rate"]], marker=marks[c], markersize=7, markerfacecolor=FA3, markeredgecolor="#ffffff", markeredgewidth=1, linestyle="none", zorder=3)
    axes[0].set_ylabel("Pass rate (%)")
    axes[1].set_xlabel("Wall-clock seconds per app, 8 apps in flight on one A100")
    h = [Line2D([], [], marker=m, linestyle="none", markerfacecolor=FA3, markeredgecolor="#ffffff", markersize=7, label=c) for c, m in marks.items()]
    head(fig, "Accuracy against cost, fine-tuned tier: up and to the left is better", h, 5, handlelength=1.0, columnspacing=1.4)
    fig.savefig(FIG / "efficiency.pdf")
    plt.close(fig)


FIG.mkdir(exist_ok=True)
for f in (scoreboard, forest, planner, efficiency):
    f()
    print("wrote", f.__name__)
