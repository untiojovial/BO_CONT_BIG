"""Exp 1A (part 2): Delta_eps(Omega) for continuous Omega = +-i[1,4] and one to three bands.

usage: exp1a_delta.py CASE E1,E2,...   (eps = 10^-E, E may be fractional)
Tests Delta_eps ~ eps^gamma with gamma from Symm's equation, and the number of nodes needed:
W_n = quantiles of the equilibrium measure of the condenser (S_bg, Omega) on Omega.
"""
import json
import math
import pathlib
import sys
import time

from flint import acb, arb, ctx

from herglotzor.potential import Arcs, band_segments, ray_segment
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1" / "1a"
BANDS = {"one_band": [(1, 5)], "asym": [(-3, -1.5), (1, 2)], "internal": [(-1.5, -1), (0.75, 2)],
         "above": [(1, 2), (3, 4)], "symmetric": [(-2, -1), (1, 2)], "three": [(-3, -2), (1, 1.5), (2.5, 3)]}
W1, W2 = 1, 4


def condenser(bands, n=40):
    old, ctx.dps = ctx.dps, 30
    sb, so = band_segments(bands), ray_segment(W1, W2)
    A = Arcs(sb + so, n)
    g, f = A.harmonic_measure([False] * len(sb) + [True] * len(so))
    # equilibrium density on the arc i[1/4,1] (w chart), Chebyshev coefficients -> cumulative distribution
    o, m = A.off[-1], A.n[-1]
    pi = arb.pi()
    x = [float((pi * (2 * i + 1) / (2 * m)).cos()) for i in range(m)]
    fv = [float(f[o + j]) for j in range(m)]
    c = [sum(fj * math.cos(k * math.acos(xj)) for fj, xj in zip(fv, x)) * (2 if k else 1) / m for k in range(m)]
    q = [float(v) for v in A.masses(f)]
    ctx.dps = old
    seg = so[-1]

    def cdf(th):    # mass of {x = cos t, t in [0,th]}
        return c[0] * th + sum(c[k] * math.sin(k * th) / k for k in range(1, m))
    tot = cdf(math.pi)

    def design(n):
        out = []
        for j in range(n):
            goal, lo, hi = tot * (j + 0.5) / n, 0.0, math.pi
            for _ in range(60):
                mid = (lo + hi) / 2
                if abs(cdf(mid)) < abs(goal):
                    lo = mid
                else:
                    hi = mid
            xx = math.cos((lo + hi) / 2)
            w = complex(seg[0].mid()) + (complex(seg[1].mid()) - complex(seg[0].mid())) * (1 + xx) / 2
            out.append(abs(1 / w))
        return sorted(out)
    return float(g), sum(q[len(sb):]), design


def main(case, es, with_nodes=True):
    bands = BANDS[case]
    gam, cap, design = condenser(bands)
    OUT.mkdir(parents=True, exist_ok=True)
    for es_ in es:
        t0 = time.time()
        e = float(es_)
        eps = (arb(10) ** (-arb(es_))).mid()
        P = Problem([arb(0)], [(arb(a), arb(b)) for a, b in bands], Omega("ray", w1=arb(W1), w2=arb(W2)), ("atom", 0))
        r = solve_ambiguity(P, eps, max_rounds=16, tol=1e-13)
        d = float(r.value.log())
        rec = dict(case=case, bands=bands, omega=[W1, W2], eps_exponent=e, delta=r.value.str(25, radius=False), rel_gap_num=r.relgap,
                   polished=r.polished, gamma=gam, cap=cap, log_const=d + gam * e * math.log(10), active_nodes=len(r.keys),
                   nodes_law=cap / 2 * e * math.log(10))
        if r.relgap < 1e-9 and e == int(e):
            old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
            sl = str(max(1e-14, 10 * r.relgap))
            up, lo = certify_upper(P, eps, r, slack=sl), certify_lower(P, eps, r, slack=sl)
            if up is not None and lo is not None:
                rec["certified_lower"], rec["certified_upper"] = lo.lower().str(20, radius=False), up.upper().str(20, radius=False)
                rec["certified_rel_gap"] = float((up.upper() - lo.lower()) / lo.lower())
            ctx.dps = old
        if with_nodes and e == int(e):
            ratios, n = {}, max(1, int(0.6 * rec["nodes_law"]))
            while n < 40:
                Pn = Problem(P.atoms, P.bands, Omega("list", nodes=[acb(0, arb(w)) for w in design(n)]), P.target)
                rn = solve_ambiguity(Pn, eps, max_rounds=10, tol=1e-6)
                ratios[n] = float(rn.value / r.value)
                if ratios[n] <= 2:
                    break
                n += 1
            rec["n_factor2"], rec["n_ratios"] = n, ratios
        rec["seconds"] = round(time.time() - t0, 1)
        (OUT / f"{case}_e{es_}.json").write_text(json.dumps(rec, indent=1))
        print(rec, flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2].split(","), with_nodes=len(sys.argv) < 4)
