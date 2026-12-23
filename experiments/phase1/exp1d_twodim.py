"""Exp 1D: n free nodes in the half-plane region {Im z >= 1}, S = {0} u bands. Do optimal nodes go to
the boundary line Im z = 1?   (For the whole region the answer is exact: maximum principle.)  [NUM]
usage: exp1d_twodim.py CASE N E1,E2,...   CASE in {one, asym}
"""
import json
import pathlib
import sys
import time

import numpy as np
from flint import acb, arb
from scipy.optimize import minimize

from herglotzor.recovery import Omega, Problem, solve_ambiguity

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1" / "1d"
BANDS = {"one": [(1, 5)], "asym": [(-3, -1.5), (1, 2)]}


def value(case, e, xy):
    nodes = [acb(float(x), 1 + float(abs(y))) for x, y in np.reshape(xy, (-1, 2))]
    P = Problem([arb(0)], [(arb(a), arb(b)) for a, b in BANDS[case]], Omega("list", nodes=nodes), ("atom", 0))
    return -float(solve_ambiguity(P, f"1e-{e}", tol=1e-7, max_rounds=8, n0=30).value.log())


if __name__ == "__main__":
    case, n = sys.argv[1], int(sys.argv[2])
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(1)
    for e in map(int, sys.argv[3].split(",")):
        t0, runs = time.time(), []
        for start in range(3):
            x0 = np.column_stack([rng.uniform(-1.5, 1.5, n), rng.uniform(0.3, 1.5, n)]).ravel()
            r = minimize(lambda v: -value(case, e, v), x0, method="Nelder-Mead", options=dict(maxfev=70 * n, xatol=1e-4, fatol=1e-7))
            xy = np.reshape(r.x, (-1, 2))
            runs.append(dict(minus_log=-float(r.fun), nodes=sorted([[float(x), 1 + abs(float(y))] for x, y in xy]), evals=int(r.nfev)))
        runs.sort(key=lambda r: -r["minus_log"])
        rec = dict(case=case, n=n, eps_exponent=e, best=runs[0], all=runs, seconds=round(time.time() - t0, 1))
        (OUT / f"{case}_n{n}_e{e}.json").write_text(json.dumps(rec, indent=1))
        print(e, [(round(r["minus_log"], 5), [(round(a, 4), round(b, 4)) for a, b in r["nodes"]]) for r in runs], rec["seconds"], flush=True)
