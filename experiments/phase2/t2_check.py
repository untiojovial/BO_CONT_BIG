"""Falsification of Theorem 2: explicit design + rule (upper bound), h*phi (lower bound) against the certified Delta of 1A.
usage: t2_check.py case,case,...      [NUM]"""
import glob
import json
import pathlib
import sys
import time

import mpmath as mp
from flint import ctx

from herglotzor.continuum import Window, dual_pair, rule_error

ROOT = pathlib.Path(__file__).resolve().parents[2]
mp.mp.dps = ctx.dps = 40


def run(case):
    recs = [json.load(open(f)) for f in glob.glob(str(ROOT / f"results/phase1/1a/{case}_e*.json"))]
    recs = sorted((r for r in recs if r["eps_exponent"] == int(r["eps_exponent"])), key=lambda r: r["eps_exponent"])
    w1, w2 = recs[0]["omega"]
    W = Window([tuple(b) for b in recs[0]["bands"]], w1, w2, 40)
    out, cache = [], {}

    def built(n):
        if n not in cache:
            om = W.nodes(n)
            H = W.blaschke(om, 22)
            cache[n] = om, H, rule_error(H, om, None, grid=24), dual_pair(H, w1, w2, grid=60)
        return cache[n]

    for r in recs:
        eps = mp.mpf(10) ** -int(r["eps_exponent"])
        L, D = -mp.log(eps), mp.mpf(r["certified_lower"] or r["delta"])
        n = max(1, int(mp.ceil(L / (2 * W.V))))
        up = min((2 * (built(k)[2][0] + 2 * eps * built(k)[2][1]) / built(k)[2][2], k) for k in range(max(1, n - 1), n + 2))
        lo = max((min(2 / built(k)[3][1], 2 * eps / built(k)[3][2]) * built(k)[3][0], k) for k in range(max(1, n - 1), n + 2))
        at = built(n)[2]
        out.append(dict(e=int(r["eps_exponent"]), n=n, delta=float(D), upper_over_delta=float(up[0] / D), n_upper=up[1],
                        upper_at_n_over_delta=float(2 * (at[0] + 2 * eps * at[1]) / at[2] / D), delta_over_lower=float(D / lo[0]), n_lower=lo[1],
                        sup_R=float(at[0]), residue_sum_times_eps=float(at[1] * eps), c=[float(x) for x in built(n)[1].c]))
    return dict(case=case, bands=recs[0]["bands"], omega=recs[0]["omega"], gamma=mp.nstr(W.gamma, 20), gamma_phase1=recs[0]["gamma"], V=mp.nstr(W.V, 20),
                half_cap=mp.nstr(1 / (2 * W.V), 15), rows=out)


for case in sys.argv[1].split(","):
    t = time.time()
    r = run(case)
    (ROOT / f"results/phase2/t2_check_{case}.json").write_text(json.dumps(r, indent=1))
    print(case, "gamma", r["gamma"][:14], r["gamma_phase1"], "M", r["half_cap"], round(time.time() - t, 1), "s")
    for q in r["rows"]:
        print("  e%2d n=%d up/D %.2f (at n %.2f) D/lo %.2f  supR %.2f eps*res %.2f c %s" % (q["e"], q["n"], q["upper_over_delta"], q["upper_at_n_over_delta"], q["delta_over_lower"], q["sup_R"], q["residue_sum_times_eps"], [round(x, 2) for x in q["c"]]), flush=True)
