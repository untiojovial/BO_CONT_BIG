"""Every number of the manuscript, computed from the JSON records under results/ (and the count of Lean theorems from
lean/HerglotzOR/Axioms.lean).  Nothing is typed by hand.

usage: python paper/make_macros.py        writes paper/generated/{macros.tex, macros.json, tab_*.tex}
paper/check_numbers.py calls build() again and fails if the files on disk differ."""
import glob
import json
import math
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
RES, GEN = HERE.parent / "results", HERE / "generated"
LN10 = math.log(10)
load = lambda p: json.loads((RES / p).read_text())
WORD = {2: "Two", 3: "Three", 4: "Four", 6: "Six", 8: "Eight", 10: "Ten", 12: "Twelve", 14: "Fourteen"}


def fix(x, n):
    return f"{float(x):.{n}f}"


def sig(x, n=3):
    """n significant digits, powers of ten outside [1e-3, 1e5)."""
    x = float(x)
    if x == 0:
        return "0"
    k = math.floor(math.log10(abs(x)))
    m = round(x / 10 ** k, n - 1)
    if abs(m) >= 10:
        k, m = k + 1, m / 10
    if -3 <= k < 5:
        return f"{round(x, n - 1 - k):.{max(0, n - 1 - k)}f}"
    return f"{m:.{n - 1}f}\\times10^{{{k}}}"


def slope(e, v):
    return float(-np.polyfit(np.array(e) * LN10, np.log(np.array(v, float)), 1)[0])


def interval(bs):
    return r"\cup".join(f"[{a:g},{b:g}]" for a, b in bs)


def table(spec, head, rows):
    return "\n".join([f"\\begin{{tabular}}{{{spec}}}", r"\toprule", *head, r"\midrule", *[" & ".join(r) + r" \\" if r else r"\addlinespace" for r in rows], r"\bottomrule", r"\end{tabular}", ""])


def build():
    M, T = {}, {}

    def put(name, value, src, what):
        assert name.isalpha() and name not in M, name
        M[name] = dict(value=str(value), source=src, what=what)

    # ---- Theorem 1: certified values against the explicit bounds, and the sharp limit
    src = "phase2/t1_check.json"
    r = load(src)
    put("LatCount", len(r), src, "certified values compared with the bounds of the explicit two-sided theorem")
    put("LatUpMax", fix(max(q["upper"] / q["value"] for q in r), 2), src, "largest upper bound / value")
    put("LatLowMax", fix(max(q["value"] / q["lower"] for q in r), 2), src, "largest value / lower bound")
    assert all(q["lower"] <= q["value"] <= q["upper"] for q in r)
    src = "phase1/1b_smeared/beta5_eta1_E0_W100_e014.json"
    r = load(src)
    lim = lambda b, h: math.gamma(0.5 + b * h / (2 * math.pi)) / abs(math.gamma(0.5 - b * h / (2 * math.pi))) * (math.pi / 2) ** (b * h / math.pi)
    put("LimitRatio", fix(r["delta_normalised"] * (14 * LN10) ** (5 / math.pi) / lim(5, 1), 2), src, "certified value / sharp limit, beta=5, eta=1, W=100, eps=1e-14")
    put("LatBand", f"{r['W']:.0f}", src, "half bandwidth R of the certified values")
    fb = [load(f"phase5/finite_band_{k}.json") for k in ("beta5_eta1_E0_c0.5", "beta5_eta1_E1_c1", "beta20_eta0.25_E0_c0.25")]
    assert all(q["certified"] for f in fb for q in f["rows"])
    v = [q["over_law"] for f in fb for q in f["rows"] if q["e"] == 12]
    put("BandLo", fix(min(v), 2), "phase5/finite_band_beta*.json", "smallest value / law at eps=1e-12, W = c0 L")
    put("BandHi", fix(max(v), 2), "phase5/finite_band_beta*.json", "largest value / law at eps=1e-12, W = c0 L")
    put("BandCount", sum(len(f["rows"]) for f in fb), "phase5/finite_band_beta*.json", "certified values with W = c0 L")
    put("BandC", fix(min(f["c0"] for f in fb), 2), "phase5/finite_band_beta*.json", "smallest c0 tried")
    src = "phase5/random_noise.json"
    r = [q for q in load(src)["rows"]]
    top = [q for q in r if q["L"] == max(q["L"] for q in r)]
    put("RandL", max(q["L"] for q in r), src, "largest L = log(1/eps) of the check with Gaussian noise")
    put("RandCount", len(top), src, "configurations")
    put("RandLo", fix(min(q["lower_over_law"] for q in top), 2), src, "two-point lower bound / law at the largest L")
    put("RandHi", fix(max(q["upper_over_law"] for q in top), 2), src, "risk of the explicit rule / law at the largest L")
    assert all(q["lower_over_law"] < 1 < q["upper_over_law"] for q in r)
    src = "lean/HerglotzOR/Axioms.lean"
    put("LeanCount", (HERE.parent / src).read_text().count("\n#print axioms "), src, "headline theorems audited by lean/verify.sh")

    # ---- Theorem 2 and 3: explicit rule and dual pair against certified values
    R = [q for f in sorted(glob.glob(str(RES / "phase2/t2_check_*.json"))) for q in json.load(open(f))["rows"]]
    src = "phase2/t2_check_*.json"
    put("RuleLo", fix(min(q["upper_at_n_over_delta"] for q in R), 2), src, "explicit rule / ambiguity, smallest")
    put("RuleHi", fix(max(q["upper_at_n_over_delta"] for q in R), 2), src, "explicit rule / ambiguity, largest")
    put("PairLo", fix(min(q["delta_over_lower"] for q in R), 2), src, "ambiguity / dual pair, smallest")
    put("PairHi", fix(max(q["delta_over_lower"] for q in R), 2), src, "ambiguity / dual pair, largest")
    R = [q for q in load("phase2/t3_bounds_ray.json") if q["beta"] == 1]
    put("RayLo", fix(min(-q["minus_law"] for q in R if q["e"] >= 4), 2), "phase2/t3_bounds_ray.json", "log Delta + sqrt(8 a beta L/pi), beta=1, eps<=1e-4, smallest")
    put("RayHi", fix(max(-q["minus_law"] for q in R if q["e"] >= 4), 2), "phase2/t3_bounds_ray.json", "same, largest")

    # ---- Benchmark 1
    B1 = {c: [load(f"phase4/bench1/{c}_e{e:02d}.json") for e in range(2, 13)] for c in ("half_filled", "doped")}
    rows = []
    for c, tag in (("half_filled", "Half"), ("doped", "Doped")):
        q, src = B1[c], f"phase4/bench1/{c}_e*.json"
        assert all(x["certified_lower"] and all(x["certified"].values()) for x in q)
        g, V = float(q[0]["gamma"]), float(q[0]["V"])
        put(f"Bands{tag}", interval(q[0]["bands"]), src, "bands")
        put(f"Gamma{tag}", fix(g, 4), src, "harmonic-measure exponent")
        put(f"M{tag}", fix(1 / (2 * V), 3), src, "1/(2V)")
        put(f"Slope{tag}", fix(slope([x["e"] for x in q], [x["delta"] for x in q]), 4), src, "fitted slope")
        lc = [x["log_const"] for x in q]
        put(f"Const{tag}", fix(max(lc) - min(lc), 3), src, "oscillation of log(Delta/eps^gamma)")
        put(f"Eq{tag}", fix(max(x["ratio"]["equilibrium"] for x in q), 2), src, "worst ratio of the equilibrium design")
        put(f"Uni{tag}", f"{max(x['ratio']['uniform'] for x in q):.0f}", src, "worst ratio of equally spaced frequencies")
        put(f"Rule{tag}", fix(max(x["ratio"]["explicit_rule"] for x in q), 2), src, "worst ratio of the explicit rule")
        put(f"LogLast{tag}", fix(q[-1]["ratio"]["log"], 2), src, "geometric grid at eps=1e-12")
        put(f"LogBetter{tag}", max(x["e"] for x in q if x["ratio"]["log"] < x["ratio"]["equilibrium"]), src, "last -log10 eps with the geometric grid better")
        rows += [[f"\\multicolumn{{8}}{{l}}{{$K={interval(q[0]['bands'])}$, $\\gamma={fix(g, 4)}$}}"]]
        for x in q[::2]:
            k = x["ratio"]
            rows.append([f"$10^{{-{x['e']}}}$", f"${sig(x['delta'], 3)}$", str(x["n"])] + [fix(k[s], 2) if k[s] < 100 else f"{k[s]:.0f}" for s in ("equilibrium", "log", "uniform", "dense_log", "explicit_rule")])
        rows.append([])
    q = B1["half_filled"] + B1["doped"]
    put("Window", "[{:g},{:g}]".format(*q[0]["window"]), "phase4/bench1", "frequency window")
    put("NodesLo", min(x["n"] for x in q), "phase4/bench1", "fewest nodes")
    put("NodesHi", max(x["n"] for x in q), "phase4/bench1", "most nodes")
    mc = [m for x in q for m in x["monte_carlo"].values()]
    assert all(m["covered"] == m["draws"] for m in mc)
    put("BoneTrials", f"{sum(m['draws'] for m in mc):,}".replace(",", r"\,"), "phase4/bench1", "covered Monte Carlo trials")
    T["tab_bench1"] = table("lcccccccc"[:8], [r"$\varepsilon$ & $\Delta_\varepsilon(\Omega)$ & $n$ & equilibrium & geometric & equispaced & 200 geom. & explicit rule \\"], rows[:-1])
    for e, t in ((13, "A"), (14, "B"), (15, "C")):
        x = load(f"phase4_extra/equilibrium_margin_e{e}.json")
        y = {z["n"]: z for z in x["rows"]}
        put(f"Margin{t}", fix(y[x["protocol_n"]]["ratio"], 3), f"phase4_extra/equilibrium_margin_e{e}.json", f"equilibrium design, eps=1e-{e} (exploratory)")
        if e == 14:
            put("MarginLess", fix(y[x["protocol_n"] - 1]["ratio"], 2), f"phase4_extra/equilibrium_margin_e{e}.json", "one node less")
            put("MarginMore", fix(y[x["protocol_n"] + 1]["ratio"], 2), f"phase4_extra/equilibrium_margin_e{e}.json", "one node more")

    # ---- Benchmark 2
    src, B2 = "phase4/bench2/*.json", {k: [load(f"phase4/bench2/{k}_{i}.json") for i in range(3)] for k in ("bw", "hubbard", "qcd")}
    allr = [x for v in B2.values() for x in v]
    KEYS = ["minimax", "bg_worst_case", "bg_balanced", "tikhonov", "projection", "pick"]
    ALL = KEYS + ["minimax_wide"]
    assert all(x["covered"] == x["covered_wide"] == x["trials"] for x in allr)
    put("BtwoTrials", f"{sum(x['trials'] for x in allr):,}".replace(",", r"\,"), src, "noisy data sets, all covered")
    put("BtwoFreq", allr[0]["N"], src, "Matsubara frequencies used")
    put("BtwoEnergies", len(allr[0]["E"]), src, "energies")
    rel = [x["random"]["minimax"]["rms"] / min(x["random"][k]["rms"] for k in ALL) for x in allr]
    put("RmsLo", fix(min(rel), 2), src, "minimax RMS / best RMS, smallest")
    put("RmsHi", fix(max(rel), 1), src, "minimax RMS / best RMS, largest")
    best = [min(ALL, key=lambda k: x["random"][k]["rms"]) for x in allr]
    assert "minimax" not in best and set(best) == {"bg_worst_case", "pick"}
    put("BgWins", best.count("bg_worst_case"), src, "cases won by Backus-Gilbert with its own worst-case bound")
    put("PickWins", best.count("pick"), src, "cases won by the Nevanlinna-Pick centre")
    q = [b / a for x in allr for a, b in zip(x["half_width"], x["bound_bg_worst_case"])]
    put("BgBoundLo", fix(min(q), 2), src, "best Backus-Gilbert guarantee / minimax guarantee, smallest")
    put("BgBoundHi", fix(max(q), 2), src, "same, largest")
    miss = [1 - x["pick_disc_contains_truth"] / x["trials"] for x in allr]
    put("PickMissLo", f"{100 * min(miss):.0f}", src, "per cent of trials with the truth outside the noiseless disc, smallest")
    put("PickMissHi", f"{100 * max(miss):.0f}", src, "same, largest")
    gain = [np.mean(v[0]["half_width"]) / np.mean(v[2]["half_width"]) for v in B2.values()]
    put("GainLo", fix(min(gain), 1), src, "half width at 1e-2 / at 1e-6, smallest")
    put("GainHi", fix(max(gain), 1), src, "same, largest")
    rows, label = [], dict(bw="Breit--Wigner", hubbard="two bands", qcd="threshold")
    for k, v in B2.items():
        P = v[0]["parameters"]
        tag = dict(bw="Bw", hubbard="Hub", qcd="Qcd")[k]
        put(f"{tag}Width", fix(np.mean(v[2]["half_width"]), 3), src, "mean certified half width at 1e-6")
        put(f"{tag}Mean", fix(np.mean(v[2]["truth"]), 3), src, "mean true smeared density")
        put(f"{tag}Param", f"S=[{P['S'][0]:g},{P['S'][1]:g}],\\ \\beta={P['beta']:g},\\ \\eta={P['eta']:g}", src, "parameters")
        for x in v:
            m = min(ALL, key=lambda s: x["random"][s]["rms"])
            rows.append([label[k] if x is v[0] else "", f"$10^{{{round(math.log10(x['eps']))}}}$", f"{np.mean(x['half_width']):.3f}", f"{np.mean(x['bound_bg_worst_case']):.3f}"]
                        + [(r"\textbf{%s}" if s == m else "%s") % f"{x['random'][s]['rms']:.4f}" for s in KEYS])
        rows.append([])
    T["tab_bench2"] = table("llcccccccc", [r"& & \multicolumn{2}{c}{guaranteed half width} & \multicolumn{6}{c}{root mean square error, random noise} \\", r"\cmidrule(lr){3-4}\cmidrule(lr){5-10}",
                                           r"spectrum & $\varepsilon$ & minimax & BG & minimax & BG & BG$'$ & Tikh. & proj. & Pick \\"], rows[:-1])

    # ---- Benchmark 3
    src, rows = "phase4/bench3/angles_*.json", []
    A = [load(f"phase4/bench3/angles_{i}.json") for i in range(3)]
    g = A[0]["gamma"]
    put("GammaOne", fix(g["S1"], 4), src, "exponent of the first band")
    put("GammaTwo", fix(g["S2"], 4), src, "exponent of the second band")
    put("GammaUnion", fix(g["union"], 4), src, "exponent of the union")
    put("BandOne", interval(A[0]["bands"][:1]), src, "first band")
    put("BandTwo", interval(A[0]["bands"][1:]), src, "second band")
    put("BthreeWindow", "[{:g},{:g}]".format(*A[0]["window"]), src, "window")
    dg = []
    for a, th in zip(A, (r"\pi/2", "0.3", "0.05")):
        assert a["certified"] == a["solved"]
        late = [x for x in a["rows"] if x["e"] >= 6]
        s = [fix(slope([x["e"] for x in late], [x[k] for x in late]), 4) for k in ("full", "diagonal", "channel")]
        last, by = a["rows"][-1], {x["e"]: x for x in a["rows"]}
        dg += [x["diagonal"] / x["full"] for x in a["rows"]]
        first = min(x["e"] for x in a["rows"] if all(y["full"] < y["channel"] for y in a["rows"] if y["e"] >= x["e"]))
        rows.append([f"${th}$", *s, f"${sig(last['full'], 3)}$", f"${sig(last['channel'], 3)}$", sig(last["channel"] / last["full"], 3), f"$10^{{-{first}}}$"])
    put("DiagLo", fix(min(dg), 2), src, "diagonal bound / full bound, smallest")
    put("DiagHi", fix(max(dg), 2), src, "same, largest")
    put("ThetaSmall", "0.05", src, "smallest angle")
    T["tab_bench3"] = table("lccccccc", [r"& \multicolumn{3}{c}{slope for $\varepsilon\le10^{-6}$} & \multicolumn{3}{c}{bounds at $\varepsilon=10^{-12}$} & better \\", r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}",
                                         r"$\vartheta$ & full & diagonals & channel & full & channel & ratio & from \\"], rows)
    o = load("phase4/bench3/offdiag.json")
    put("GammaUpper", fix(o["gamma_upper"], 4), "phase4/bench3/offdiag.json", "exponent of G_12 on the upper window only")
    x = o["rows"][-1]
    put("OffFull", sig(x["full"], 3), "phase4/bench3/offdiag.json", "ambiguity of the off-diagonal weight at 1e-4, full matrix")
    put("OffHalf", sig(x["g12_only"], 3), "phase4/bench3/offdiag.json", "same, G_12 on the upper window only")

    # ---- Benchmark 4
    names = ["exponents", "constants", "residues_symmetric", "residues_other", "residues_gapped", "residues_gapless", "gaps_gapless", "gaps_band", "gaps_two", "gaps_ray", "gaps_window", "gaps_window_2"]
    R4 = [x for n in names for x in load(f"phase4/bench4/{n}.json")["rows"]]
    src = "phase4/bench4/*.json"
    put("Checks", len(R4), src, "independent comparisons")
    put("ChecksDigits", min(x["digits"] for x in R4), src, "fewest agreeing digits")
    put("ChecksArb", sum(x["kind"] == "ARB" for x in R4), src, "certified primal-dual gaps")
    pick = [("exponents", 0, r"$\gamma$, $K=[-3,-1]\cup[1,3]$, $\Omega=i[\tfrac12,6]$"), ("exponents", 1, r"$V$, same"), ("exponents", 4, r"$\gamma$, $K=[1,5]$, $\Omega=i[1,\infty)$"),
            ("constants", 0, r"$C_*$, $\beta=8$, $z_*=\tfrac34+\tfrac i2$"), ("constants", 2, r"limit in Theorem~\ref{thm:sharp}, same"), ("constants", 6, r"$C_*$, $\beta=5$, $z_*=-\tfrac52+i$"),
            ("gaps_gapless", 1, r"$\Delta_\varepsilon$, smeared, $\varepsilon=10^{-8}$"), ("gaps_ray", 1, r"$\Delta_\varepsilon$, half-line, $\varepsilon=10^{-8}$"), ("gaps_window", 1, r"$\Delta_\varepsilon$, two bands, $\varepsilon=10^{-8}$")]
    rows = []
    for n, i, lab in pick:
        x = load(f"phase4/bench4/{n}.json")["rows"][i]
        how = x["method"] if x["kind"] == "NUM" else "certified primal and dual bounds"
        how = {"elliptic integral / Symm": "elliptic integral; integral equation", "elliptic (BO_Big Thm 13) / Symm": "elliptic integral; integral equation"}.get(how, how.replace(" / ", "; "))
        how = how.replace("extrapolated product, 262144 factors", "extrapolated product").replace("extrapolated product and quadrature", "product and quadrature")
        rows.append([lab, x["value"][:16].rstrip("."), str(x["digits"]), how, x["kind"].lower()])
        assert x["value"][0].isdigit()
    T["tab_verification"] = table("lllll", [r"quantity & value & digits & two independent computations & type \\"], rows)
    return M, T


def render(M):
    out = ["% Generated by paper/make_macros.py from results/**/*.json.  Do not edit."]
    out += [f"\\newcommand{{\\res{k}}}{{\\ensuremath{{{v['value']}}}}}" for k, v in M.items()]
    return "\n".join(out) + "\n"


def files():
    M, T = build()
    return {"macros.tex": render(M), "macros.json": json.dumps(M, indent=1, ensure_ascii=False) + "\n", **{k + ".tex": "% Generated by paper/make_macros.py.  Do not edit.\n" + v for k, v in T.items()}}


if __name__ == "__main__":
    GEN.mkdir(exist_ok=True)
    F = files()
    for k, v in F.items():
        (GEN / k).write_text(v)
    print(len(json.loads(F["macros.json"])), "macros;", len(F) - 2, "tables")
