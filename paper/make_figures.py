"""Vector figures of the manuscript, drawn from the JSON records under results/ (and closed forms of the paper).
usage: python paper/make_figures.py [out_dir]      default paper/figures"""
import json
import math
import pathlib
import sys

import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

HERE = pathlib.Path(__file__).resolve().parent
RES = HERE.parent / "results"
LN10 = math.log(10)
load = lambda p: json.loads((RES / p).read_text())
BLUE, ORANGE, AQUA, VIOLET = "#257de0", "#f47230", "#00b894", "#6a4ce2"       # validated palette, fixed order; every series is also labelled
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"pdf.fonttype": 42, "font.family": "serif", "font.serif": ["STIXGeneral"], "mathtext.fontset": "stix", "font.size": 8.5, "axes.titlesize": 8.5, "axes.labelsize": 8.5,
                     "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5, "axes.edgecolor": SOFT, "axes.linewidth": 0.6, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.labelcolor": INK, "text.color": INK, "axes.spines.top": False, "axes.spines.right": False, "grid.color": GRID, "grid.linewidth": 0.5, "lines.linewidth": 1.4,
                     "legend.frameon": False, "axes.axisbelow": True, "savefig.bbox": "tight", "savefig.pad_inches": 0.02})


def legend(fig, items, y=-0.02):
    """One legend below the panels: (label, artist)."""
    fig.legend([a for _, a in items], [t for t, _ in items], loc="upper center", ncol=len(items), bbox_to_anchor=(0.5, y), columnspacing=1.5, handlelength=1.9, handletextpad=0.5)


line = lambda c, m=None, ls="-", lw=1.4: Line2D([], [], color=c, marker=m, ls=ls, lw=lw, ms=4, mec="white", mew=0.4)
area = lambda c, a=0.2: Patch(color=c, alpha=a, lw=0)


def grid(ax):
    ax.grid(True, axis="y")
    ax.tick_params(length=2.5, width=0.5)


def eps_axis(ax, es):
    ax.set_xticks(es)
    ax.set_xticklabels([f"$10^{{-{e}}}$" for e in es])
    ax.set_xlabel(r"noise level $\varepsilon$")


def geometry():
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 1.95))
    for ax, t in zip(axs, ("(a) smeared density, no gap", "(b) bands and a window", "(c) isolated mass, lattice data")):
        ax.set_xlim(-3.4, 3.4), ax.set_ylim(-2.1, 3.1), ax.axis("off"), ax.set_title(t, loc="left")
        ax.plot([-3.3, 3.3], [0, 0], color=SOFT, lw=0.5), ax.plot([0, 0], [-2, 2.9], color=SOFT, lw=0.5)
    lat = np.arange(0.35, 2.9, 0.62)
    band = lambda ax, a, b: ax.add_patch(Rectangle((a, -0.09), b - a, 0.18, fc=ORANGE, ec="none"))
    a, b, c = axs
    band(a, -3.3, 3.3)
    a.plot(0 * lat, lat, "o", ms=4, color=BLUE)
    a.plot([1.3], [0.45], marker="*", ms=8, color=INK), a.text(1.55, 0.5, r"$z_*=E_0+i\eta$")
    a.text(0.25, 2.55, r"$i\omega_k$"), a.text(-3.2, -0.65, r"$S=\mathbb{R}$")
    band(b, -3, -1.1), band(b, 0.9, 2.7)
    for s in (1, -1):
        b.plot([0, 0], [0.7 * s, (2.4 if s > 0 else 1.9) * s], color=BLUE, lw=3, solid_capstyle="butt", alpha=1 if s > 0 else 0.35)
    b.plot([0], [0], "D", ms=5, color=INK), b.text(0.25, 0.3, r"$r_0$"), b.text(0.25, 1.6, r"$\Omega$"), b.text(0.25, -1.6, r"$\bar\Omega$"), b.text(-3, -0.65, r"$K$"), b.text(0.95, -0.65, r"$K$")
    band(c, 1, 3.3)
    c.plot(0 * lat, lat, "o", ms=4, color=BLUE)
    c.plot([0], [0], "D", ms=5, color=INK), c.text(-0.75, -0.65, r"$0$"), c.text(0.25, 2.55, r"$i\omega_k$"), c.text(1.1, -0.65, r"$K=[a,\infty)$")
    return fig


def lattice_law():
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.25), sharey=True)
    rows = load("phase2/t1_check.json")
    for ax, (b, h, E0) in zip(axs, ((5.0, 1.0, 0.0), (5.0, 1.0, 1.0), (20.0, 0.25, 0.0))):
        r = sorted((q for q in rows if (q["beta"], q["eta"], q["E0"]) == (b, h, E0)), key=lambda q: q["e"])
        assert r, (b, h, E0)
        e = np.array([q["e"] for q in r])
        ax.fill_between(e, [q["lower"] for q in r], [q["upper"] for q in r], color=BLUE, alpha=0.18, lw=0)
        x = np.linspace(e.min(), e.max(), 200)
        p, z = b * h / math.pi, complex(h, -E0) * b / (2 * math.pi)
        import mpmath as mp
        C = float(abs(mp.gamma(0.5 + z) / mp.gamma(0.5 - z)))
        ax.plot(x, C * (math.pi / 2) ** p * (x * LN10) ** -p, color=ORANGE, ls="--")
        ax.plot(e, [q["value"] for q in r], "o", ms=4.5, color=BLUE, mec="white", mew=0.6)
        ax.set_yscale("log"), grid(ax), eps_axis(ax, [2, 6, 10, 14] if e.max() > 12 else [2, 6, 10])
        ax.set_title(rf"$\beta={b:g},\ \eta={h:g},\ E_0={E0:g}$", loc="left")
    axs[0].set_ylabel(r"$\pi\eta\,\Delta_\varepsilon$")
    legend(fig, [("certified value", line(BLUE, "o", "none")), ("explicit bounds", area(BLUE, 0.18)), ("sharp limit law", line(ORANGE, ls="--"))])
    fig.subplots_adjust(wspace=0.08)
    return fig


def equilibrium():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.1))
    y = np.linspace(0.001, 5, 800)
    r1 = np.where(y < 1, 1, 2 / np.pi * np.arcsin(1 / np.maximum(y, 1)))
    r2 = np.where(y < 1, 1, 1 - np.sqrt(np.clip(1 - 1 / np.maximum(y, 1), 0, 1)))
    axs[0].plot(y, r1, color=BLUE), axs[0].plot(y, r2, color=ORANGE, ls="--")
    axs[0].text(2.6, 0.33, "smeared density"), axs[0].text(1.75, 0.07, "half-line spectrum")
    axs[0].set_ylabel(r"density of zeros $\rho/\lambda$"), axs[0].text(0.08, 1.05, "every lattice point is used", fontsize=7.5)
    u = np.linspace(1e-4, 1, 4001)
    f1 = np.concatenate([[0], np.cumsum((np.arccosh(1 / u[1:]) + np.arccosh(1 / u[:-1])) / 2 * np.diff(u))]) * 2 / np.pi
    v1 = np.interp(np.minimum(y, 1), u, f1)
    s = np.sqrt(np.minimum(y, 1))
    v2 = 2 / np.pi * (s * np.sqrt(1 - s * s) + np.arcsin(s))
    axs[1].plot(y, v1, color=BLUE), axs[1].plot(y, v2, color=ORANGE, ls="--")
    axs[1].set_ylabel(r"potential $v/\Lambda$"), axs[1].text(2.0, 0.88, r"$v=\Lambda$ beyond $\omega_*$")
    for ax in axs:
        ax.set_xlabel(r"$\omega/\omega_*$"), grid(ax), ax.set_xlim(0, 5), ax.set_ylim(0, 1.18), ax.axvline(1, color=SOFT, lw=0.6, ls=":")
    fig.subplots_adjust(wspace=0.28)
    return fig


def designs():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.4), sharey=True)
    for ax, c, t in zip(axs, ("half_filled", "doped"), ("symmetric bands", "asymmetric bands")):
        R = [load(f"phase4/bench1/{c}_e{e:02d}.json") for e in range(2, 13)]
        e = [q["e"] for q in R]
        for k, col, m in (("equilibrium", BLUE, "o"), ("uniform", ORANGE, "s"), ("log", AQUA, "^"), ("explicit_rule", VIOLET, "D")):
            ax.plot(e, [q["ratio"][k] for q in R], color=col, marker=m, ms=3.6, mec="white", mew=0.4)
        ax.set_yscale("log"), grid(ax), eps_axis(ax, [2, 4, 6, 8, 10, 12]), ax.set_ylim(0.9, 2500), ax.set_title(t, loc="left")
        ax.set_yticks([1, 10, 100, 1000]), ax.set_yticklabels(["1", "10", "100", "1000"])
    axs[0].set_ylabel("ambiguity / full window")
    legend(fig, [("equilibrium", line(BLUE, "o")), ("equispaced", line(ORANGE, "s")), ("geometric", line(AQUA, "^")), ("explicit rule, not optimised", line(VIOLET, "D"))])
    fig.subplots_adjust(wspace=0.08)
    return fig


def spectra():
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.15))
    for ax, k, t in zip(axs, ("bw", "hubbard", "qcd"), ("Breit–Wigner", "two bands", "threshold")):
        r = load(f"phase4/bench2/{k}_2.json")
        E, m, w = np.array(r["E"]), np.array(r["example"]["minimax"]), np.array(r["half_width"])
        ax.fill_between(E, m - w, m + w, color=BLUE, alpha=0.2, lw=0)
        ax.plot(E, r["truth"], color=INK, lw=1.2)
        ax.plot(E, m, color=BLUE), ax.plot(E, r["example"]["bg_worst_case"], color=ORANGE, ls="--")
        ax.set_title(t, loc="left"), ax.set_xlabel(r"energy $E_0$"), grid(ax), ax.axhline(0, color=SOFT, lw=0.5)
    axs[0].set_ylabel(r"$A_\eta(E_0)$")
    legend(fig, [("true smeared density", line(INK, lw=1.2)), ("minimax rule, one noisy data set", line(BLUE)), ("its guaranteed interval", area(BLUE)), ("Backus–Gilbert, same data", line(ORANGE, ls="--"))], -0.08)
    fig.subplots_adjust(wspace=0.3)
    return fig


def matrix():
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.25), sharey=True)
    for i, (ax, th) in enumerate(zip(axs, (r"\pi/2", "0.3", "0.05"))):
        r, s = load(f"phase4/bench3/angles_{i}.json"), load(f"phase4/bench3/sdp_{i}.json")
        e = np.array([q["e"] for q in r["rows"]])
        ax.fill_between(e, [q["lower"] for q in r["rows"]], [q["full"] for q in r["rows"]], color=BLUE, alpha=0.18, lw=0)
        ax.plot(e, [q["full"] for q in r["rows"]], color=BLUE, marker="o", ms=3.4, mec="white", mew=0.4)
        ax.plot(e, [q["channel"] for q in r["rows"]], color=ORANGE, marker="s", ms=3.4, mec="white", mew=0.4, ls="--")
        x = [q["e"] for q in s["rows"] if q["e"] >= 2]
        ax.plot(x, [q["value"] for q in s["rows"] if q["e"] >= 2], "x", ms=4.5, color=INK, mew=1.1)
        ax.set_yscale("log"), grid(ax), eps_axis(ax, [2, 5, 8, 11]), ax.set_title(rf"$\vartheta={th}$", loc="left")
    axs[0].set_ylabel("ambiguity of the total weight")
    legend(fig, [("full matrix, upper bound", line(BLUE, "o")), ("proved range", area(BLUE, 0.18)), ("one channel at a time", line(ORANGE, "s", "--")), ("conic program", Line2D([], [], color=INK, marker="x", ls="none", ms=4.5, mew=1.1))])
    fig.subplots_adjust(wspace=0.08)
    return fig


FIGS = dict(fig1_geometry=geometry, fig2_lattice_law=lattice_law, fig3_equilibrium=equilibrium, fig4_designs=designs, fig5_spectra=spectra, fig6_matrix=matrix)

if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "figures"
    out.mkdir(exist_ok=True)
    for k, f in FIGS.items():
        fig = f()
        fig.savefig(out / f"{k}.pdf", metadata=dict(CreationDate=None, Producer=None, Creator="paper/make_figures.py"))
        plt.close(fig)
    print("wrote", ", ".join(FIGS))
