"""Exploratory, NOT part of the frozen protocol: written after seeing the final results of benchmark 1.
How the loss of the equilibrium design depends on the margin n - L/2V, for the half-filled case and eps below 1e-12.  The ambiguities are certified in ball arithmetic.
usage: equilibrium_margin.py E"""
import json
import pathlib
import sys

import mpmath as mp
from flint import acb, arb, ctx

from herglotzor.continuum import Window
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

mp.mp.dps = ctx.dps = 40
bands, w1, w2, e = [(-3, -1), (1, 3)], 0.5, 6, int(sys.argv[1])
W, L, eps = Window(bands, w1, w2, 40), e * mp.log(10), f"1e-{e}"
n = int(mp.ceil(L / (2 * W.V))) + 1


def problem(omega):
    return Problem([arb(0)], [(arb(a), arb(b)) for a, b in bands], omega, ("atom", 0))


def certified(P, slack):
    r = solve_ambiguity(P, eps, tol=1e-10)
    old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
    up, lo = certify_upper(P, eps, r, slack=slack), certify_lower(P, eps, r, slack=slack)
    ctx.dps = old
    return r, up is not None and lo is not None


full, ok = certified(problem(Omega("ray", w1=arb(w1), w2=arb(w2))), "1e-8")
rows = []
for m in (n - 1, n, n + 1):
    q, c = certified(problem(Omega("list", nodes=[acb(0, arb(mp.nstr(x, 38)).mid()) for x in W.nodes(m)])), "1e-6")
    rows.append(dict(n=m, margin=float(m - L / (2 * W.V)), ratio=float(q.value / full.value), relgap=q.relgap, certified=c))
out = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase4_extra"
(out / f"equilibrium_margin_e{e}.json").write_text(json.dumps(dict(status="exploratory, outside the frozen protocol", bands=bands, window=[w1, w2], e=e, protocol_n=n, relgap_full=full.relgap, certified_full=ok, rows=rows), indent=1))
print(e, ok, [(q["n"], round(q["ratio"], 4), q["certified"]) for q in rows])
