import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, PathPatch
from matplotlib.path import Path as MPath

HERE = Path(__file__).resolve().parent
RES = HERE.parent / "research" / "fa3" / "eval" / "results"
DEV = RES / "fa3-dev"
RUNS = Path("D:/UMass-Amherst/Fall 2026/CS682/Project/bgrsft_scratch/eval/runs")
FIG = HERE / "figures"
DATA = HERE / "data"

BASE, W12, FA3 = "#2a78d6", "#1baf7a", "#eb6834"
INK, INK2, MUTED, GRID, AXIS = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
CM = 1 / 2.54
W = 25.8 * CM
CELLS = ["G-single", "G-scaffold", "S-scaffold", "Gs-scaffold", "S-single"]
SHORT = ["G-\nsingle", "G-\nscaf.", "S-\nscaf.", "Gs-\nscaf.", "S-\nsingle"]
FAMS = [("qwen35", "Qwen3.5", "4B | 2B, 2B, 0.8B"), ("llama32", "Llama 3.2", "3B | 1B x 3"), ("gemma4", "Gemma 4", "E4B | E2B x 3")]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13.5, "axes.titlesize": 14, "axes.labelsize": 13.5, "xtick.labelsize": 12.5,
                     "ytick.labelsize": 12.5, "legend.fontsize": 12.5, "pdf.fonttype": 42, "axes.edgecolor": AXIS, "axes.linewidth": 0.8,
                     "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK2, "ytick.labelcolor": INK2, "axes.labelcolor": INK2,
                     "text.color": INK, "hatch.linewidth": 1.4})


def load(name):
    return json.loads((DEV / name).read_text(encoding="utf-8"))


def frame(ax, grid="y"):
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis=grid, color=GRID, linewidth=0.8)
    ax.tick_params(length=0)


def bars(ax, xs, hs, w, color, hatch=None):
    ax.figure.canvas.draw()
    r = 2.6 * ax.figure.dpi / 72
    (x0, y0), (x1, y1) = ax.transData.inverted().transform([(0, 0), (r, r)])
    rx, ry = x1 - x0, y1 - y0
    for x, h in zip(xs, hs):
        a, b, t = x - w / 2, x + w / 2, min(ry, h)
        v = [(a, 0), (a, h - t), (a, h), (a + rx, h), (b - rx, h), (b, h), (b, h - t), (b, 0), (a, 0)]
        c = [MPath.MOVETO, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CURVE3, MPath.CURVE3, MPath.LINETO, MPath.CLOSEPOLY]
        ax.add_patch(PathPatch(MPath(v, c), facecolor=color, edgecolor="#ffffff" if hatch else "none", linewidth=0, hatch=hatch, zorder=2))


def whisk(ax, xs, los, his):
    ax.vlines(xs, los, his, color=INK, linewidth=1.1, zorder=3)


def floors(ax, xs, keys, cells, levels, pad):
    for x, k in zip(xs, keys):
        if levels[k] == "floor":
            ax.text(x, 100 * cells[k]["ci95"][1] + pad, "f", ha="center", va="bottom", fontsize=12, color=INK2, style="italic")


def layout(fig, top, bottom, left=0.072, right=0.995, **kw):
    h = fig.get_figheight() / CM
    fig.subplots_adjust(left=left, right=right, top=1 - top / h, bottom=bottom / h, **kw)


def title(fig, text, x):
    fig.suptitle(text, x=x, ha="left", va="top", fontsize=15, fontweight="bold", y=1 - 0.1 * CM / fig.get_figheight())


def legend(fig, handles, x, ncol, **kw):
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(x, 1 - 0.72 * CM / fig.get_figheight()), ncol=ncol, frameon=False, **kw)


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf")
    fig.savefig(FIG / f"{name}.png", dpi=110)
    plt.close(fig)


def scoreboard():
    d = load("compare_all.json")
    cells, levels = d["primary"]["cells"], d["levels"]
    fig, axes = plt.subplots(1, 3, figsize=(W, 17.5 * CM), sharey=True)
    layout(fig, 2.3, 1.45, wspace=0.06)
    for ax, (fam, label, sizes) in zip(axes, FAMS):
        frame(ax)
        ax.set_xlim(-0.6, 4.6)
        ax.set_ylim(0, 100)
        ax.set_xticks(range(5), SHORT)
        ax.set_title(f"{label}  ({sizes})", fontsize=13, color=INK, pad=6)
        for off, tier, color in ((-0.19, "", BASE), (0.19, "-fa3", FA3)):
            ks = [f"{fam}:{c}{tier}" for c in CELLS]
            xs = [i + off for i in range(5)]
            bars(ax, xs, [100 * cells[k]["mean_rate"] for k in ks], 0.34, color)
            whisk(ax, xs, [100 * cells[k]["ci95"][0] for k in ks], [100 * cells[k]["ci95"][1] for k in ks])
            floors(ax, xs, ks, cells, levels, 2.5)
    axes[0].set_ylabel("Workflow pass rate (%)")
    title(fig, "Functional accuracy on 35 dev specs: untrained against fine-tuned", 0.072)
    h = [Patch(color=BASE, label="Base (untrained)"), Patch(color=FA3, label="Fine-tuned (FA3 v1)"), Line2D([], [], color=INK, linewidth=1.1, label="95% CI over specs"),
         Line2D([], [], linestyle="none", marker="$f$", color=INK2, markersize=8, label="cell at the floor")]
    legend(fig, h, 0.064, 4, handlelength=1.3, columnspacing=1.6)
    save(fig, "scoreboard")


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
    fig, ax = plt.subplots(figsize=(W, 15.5 * CM))
    layout(fig, 2.5, 1.55, left=0.425, right=0.785)
    frame(ax, "x")
    ax.spines["left"].set_visible(False)
    noise = same["ci95"]
    ax.axvspan(100 * noise[0], 100 * noise[1], color=MUTED, alpha=0.13, linewidth=0, zorder=0)
    ax.axvline(0, color=INK2, linewidth=1.0, zorder=1)
    style = {"first": ("o", BASE, BASE), "second": ("o", "#ffffff", BASE), "pooled": ("D", BASE, BASE), "na": ("o", MUTED, MUTED)}
    y, ticks = 0, []
    for row in rows:
        if row is None:
            y -= 0.5
            continue
        name, p, kind = row
        m, (lo, hi) = 100 * p["mean_diff"], [100 * v for v in p["ci95"]]
        marker, face, color = style[kind]
        ax.hlines(y, lo, hi, color=color, linewidth=2, zorder=2)
        ax.plot([m], [y], marker=marker, markersize=8.5, markerfacecolor=face, markeredgecolor=color, markeredgewidth=1.8, linestyle="none", zorder=3)
        ax.text(1.03, y, f"{m:+.1f}  [{lo:+.1f}, {hi:+.1f}]", transform=ax.get_yaxis_transform(), va="center", ha="left", fontsize=12.5, color=INK)
        ticks.append((y, name))
        y -= 1
    ax.set_ylim(y + 0.4, 0.7)
    ax.set_xlim(-16, 22)
    ax.set_yticks([t for t, _ in ticks], [n for _, n in ticks])
    ax.set_xlabel("S-scaffold minus Gs-scaffold, percentage points")
    ax.text(1.03, 1.01, "points [95% CI]", transform=ax.transAxes, va="bottom", ha="left", fontsize=11.5, color=INK2)
    title(fig, "Primary contrast: three role specialists against one small model in all roles", 0.012)
    h = [Line2D([], [], marker="o", color=BASE, markerfacecolor=BASE, markersize=8, linewidth=2, label="first training seed (decision rule)"),
         Line2D([], [], marker="o", color=BASE, markerfacecolor="#ffffff", markeredgewidth=1.8, markersize=8, linewidth=2, label="second training seed"),
         Line2D([], [], marker="D", color=BASE, markerfacecolor=BASE, markersize=7.5, linewidth=2, label="both seeds pooled"),
         Line2D([], [], marker="o", color=MUTED, markerfacecolor=MUTED, markersize=8, linewidth=2, label="not a test of specialization"),
         Patch(color=MUTED, alpha=0.13, label="noise band (identical weights)")]
    legend(fig, h, 0.005, 3, handlelength=1.5, columnspacing=1.5, fontsize=12, handletextpad=0.5, labelspacing=0.3)
    save(fig, "forest")


def ablation():
    d = load("compare_qwen35_ns.json")
    cells, levels = d["primary"]["cells"], d["levels"]
    names = ["G-single", "G-scaffold", "S-scaffold", "S-single"]
    tiers = [("", BASE, None, "Base"), ("-w12", W12, None, "W12 teacher data only"), ("-fa3", FA3, None, "FA3 v1 (with W12 supplement)"), ("-fa3ns", FA3, "////", "FA3 v1 without the supplement")]
    fig, ax = plt.subplots(figsize=(W, 7.5 * CM))
    layout(fig, 1.75, 0.95)
    frame(ax)
    ax.set_xlim(-0.5, 3.5)
    ax.set_ylim(0, 80)
    ax.set_xticks(range(4), ["G-single (4B)", "G-scaffold (4B)", "S-scaffold (2B, 2B, 0.8B)", "S-single (2B)"])
    for j, (tier, color, hatch, _) in enumerate(tiers):
        ks = [c + tier for c in names]
        xs = [i + (j - 1.5) * 0.14 for i in range(4)]
        bars(ax, xs, [100 * cells[k]["mean_rate"] for k in ks], 0.115, color, hatch)
        whisk(ax, xs, [100 * cells[k]["ci95"][0] for k in ks], [100 * cells[k]["ci95"][1] for k in ks])
        floors(ax, xs, ks, cells, levels, 1.5)
    ax.set_ylabel("Workflow pass rate (%)")
    title(fig, "Ablation in Qwen3.5: what the capped W12 supplement contributes", 0.072)
    h = [Patch(facecolor=c, hatch=ht, edgecolor="#ffffff", linewidth=0, label=lab) for _, c, ht, lab in tiers]
    legend(fig, h, 0.064, 4, handlelength=1.4, columnspacing=1.0, fontsize=11.5, handletextpad=0.5)
    save(fig, "ablation")


def rate(g):
    w = g.get("workflows") or {}
    return sum(1 for v in w.values() if v) / len(w) if w else 0.0


def plan_split():
    out = DATA / "plan_split.json"
    if out.exists():
        return json.loads(out.read_text(encoding="utf-8"))
    res = {}
    for run in ("dev-qwen35-fa3-colab", "dev-qwen35-fa3s2-colab", "dev-gemma4-fa3-colab", "dev-gemma4-fa3s2-colab"):
        grades = json.loads((RES / run / "primary.json").read_text(encoding="utf-8"))["results"]
        for cell in ("G-scaffold", "Gs-scaffold", "S-scaffold"):
            own, default = [], []
            for p in (RUNS / run).glob(cell + "@*/*/logs/calls.jsonl"):
                plans = [json.loads(l)["finish_reason"] for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and json.loads(l)["stage"].startswith("plan")]
                (default if plans == ["length", "length"] else own).append(rate(grades[p.parts[-4]][p.parts[-3]]))
            if own or default:
                res[f"{run}|{cell}"] = {"own": [len(own), sum(own) / max(1, len(own))], "default": [len(default), sum(default) / max(1, len(default))]}
    out.write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    return res


def planner():
    pipe = load("compare_all.json")["pipeline"]
    split = plan_split()
    fig, (a, b) = plt.subplots(1, 2, figsize=(W, 9.4 * CM), gridspec_kw={"width_ratios": [0.92, 1.0]})
    layout(fig, 2.45, 1.75, left=0.07, right=0.985, wspace=0.6)
    frame(a)
    names = ["G-scaffold", "Gs-scaffold", "S-scaffold"]
    a.set_xlim(-0.6, 8.6)
    a.set_ylim(0, 70)
    a.set_xticks(range(9), ["G", "Gs", "S"] * 3)
    for f, (_, label, _) in enumerate(FAMS):
        a.text(3 * f + 1, -0.16, label, transform=a.get_xaxis_transform(), ha="center", va="top", fontsize=12.5, color=INK2)
    for off, tier, color in ((-0.19, "", BASE), (0.19, "-fa3", FA3)):
        ks = [f"{fam}:{c}{tier}" for fam, _, _ in FAMS for c in names]
        bars(a, [i + off for i in range(9)], [100 * pipe[k]["planner_fallback"] / pipe[k]["runs"] for k in ks], 0.34, color)
    for x in (2.5, 5.5):
        a.axvline(x, color=GRID, linewidth=0.8)
    a.set_ylabel("Apps on the fallback plan (%)")
    a.set_title("Share of apps that lost the plan", fontsize=13, loc="left", pad=8)
    frame(b, "x")
    b.spines["left"].set_visible(False)
    groups = [("Qwen3.5", "dev-qwen35-fa3-colab", names), ("Gemma 4", "dev-gemma4-fa3-colab", names), ("Gemma 4, post-hoc", "dev-gemma4-fa3s2-colab", names[1:])]
    y, ys, labels = 0, [], []
    for head, run, cs in groups:
        b.text(-0.02, y + 0.05, head, transform=b.get_yaxis_transform(), ha="right", va="center", fontsize=12.5, color=INK, fontweight="bold")
        y -= 1
        for c in cs:
            o, dft = 100 * split[f"{run}|{c}"]["own"][1], 100 * split[f"{run}|{c}"]["default"][1]
            b.hlines(y, min(o, dft), max(o, dft), color=AXIS, linewidth=2.2, zorder=1)
            b.plot([o], [y], marker="o", markersize=9.5, markerfacecolor=FA3, markeredgecolor="#ffffff", markeredgewidth=1.5, linestyle="none", zorder=3)
            b.plot([dft], [y], marker="o", markersize=9.5, markerfacecolor=INK2, markeredgecolor="#ffffff", markeredgewidth=1.5, linestyle="none", zorder=3)
            ys.append(y)
            labels.append(c)
            y -= 1
        y -= 0.35
    b.set_yticks(ys, labels)
    b.set_ylim(ys[-1] - 0.7, 0.6)
    b.set_xlim(0, 60)
    b.set_xlabel("Workflow pass rate (%)")
    b.set_title("Pass rate by the plan an app ran on", fontsize=13, loc="left", pad=8, x=-0.40)
    title(fig, "Diagnosis: the planner targets of dataset v1", 0.07)
    h = [Patch(color=BASE, label="Base"), Patch(color=FA3, label="Fine-tuned (FA3 v1)"),
         Line2D([], [], marker="o", linestyle="none", markerfacecolor=FA3, markeredgecolor="#ffffff", markersize=9.5, label="apps on a fine-tuned plan"),
         Line2D([], [], marker="o", linestyle="none", markerfacecolor=INK2, markeredgecolor="#ffffff", markersize=9.5, label="apps on the pipeline's default plan")]
    legend(fig, h, 0.062, 4, handlelength=1.2, columnspacing=1.2, fontsize=11.5, handletextpad=0.4)
    save(fig, "planner")


def efficiency():
    d = load("compare_all.json")
    cells, cost = d["primary"]["cells"], d["cost"]
    fig, axes = plt.subplots(1, 3, figsize=(W, 17.0 * CM), sharey=True, sharex=True)
    layout(fig, 2.3, 1.6, right=0.99, wspace=0.07)
    marks = dict(zip(CELLS, ["o", "s", "^", "D", "v"]))
    for ax, (fam, label, _) in zip(axes, FAMS):
        frame(ax, "both")
        ax.set_xlim(0, 105)
        ax.set_ylim(0, 80)
        ax.set_title(label, fontsize=13, pad=6)
        for c in CELLS:
            k = f"{fam}:{c}-fa3"
            ax.plot([cost[k]["wall_s"]], [100 * cells[k]["mean_rate"]], marker=marks[c], markersize=11, markerfacecolor=FA3, markeredgecolor="#ffffff", markeredgewidth=1.5, linestyle="none", zorder=3)
    axes[0].set_ylabel("Workflow pass rate (%)")
    axes[1].set_xlabel("Wall-clock seconds per app, 8 apps in flight on one A100")
    title(fig, "Accuracy against cost, fine-tuned tier: up and to the left is better", 0.072)
    h = [Line2D([], [], marker=m, linestyle="none", markerfacecolor=FA3, markeredgecolor="#ffffff", markersize=11, label=c) for c, m in marks.items()]
    legend(fig, h, 0.064, 5, handlelength=1.0, columnspacing=1.4, handletextpad=0.3)
    save(fig, "efficiency")


def design2code():
    c = load("d2c_contrasts.json")["official"]["cells"]
    fig, ax = plt.subplots(figsize=(W, 15.0 * CM))
    layout(fig, 1.75, 1.75, left=0.075)
    zy = -0.75 / (fig.get_figheight() / CM - 3.5)
    frame(ax)
    names = [("gscaf", "G-scaffold (4B)"), ("single", "Single call (4B)"), ("sscaf", "S-scaffold (2B, 2B, 0.8B)")]
    ax.set_xlim(-0.62, 2.45)
    ax.set_ylim(0, 1.0)
    ax.set_xticks(range(3), [n for _, n in names])
    for j, (tier, color) in enumerate((("base", BASE), ("w12", W12), ("fa3", FA3))):
        xs = [i + (j - 1) * 0.16 for i in range(3)]
        hs = [c[f"{tier}_{k}"]["means"][0] for k, _ in names]
        bars(ax, xs, hs, 0.13, color)
        for x, h, (k, _) in zip(xs, hs, names):
            ax.text(x, h + 0.015, f"{h:.2f}", ha="center", va="bottom", fontsize=11.5, color=INK)
            ax.text(x, zy, str(c[f"{tier}_{k}"]["zero_on_four"]), transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=12, color=INK2)
    ax.text(0.0, zy, "zero pages:", transform=ax.transAxes, ha="left", va="top", fontsize=12, color=INK2)
    ax.set_ylabel("Block-match score")
    title(fig, "Design2Code (Qwen3.5, 100 pages): screenshot to page, official scorer", 0.075)
    h = [Patch(color=BASE, label="Base"), Patch(color=W12, label="W12 teacher data"), Patch(color=FA3, label="Fine-tuned (FA3 v1)")]
    legend(fig, h, 0.066, 3, handlelength=1.3, columnspacing=1.6)
    save(fig, "design2code")


FIG.mkdir(exist_ok=True)
DATA.mkdir(exist_ok=True)
for f in (scoreboard, forest, ablation, planner, efficiency, design2code):
    f()
    print("wrote", f.__name__)
