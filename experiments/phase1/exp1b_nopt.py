"""Exp 1B: N_opt(eps, beta) = least N such that the first N Matsubara frequencies give Delta within a factor q of the
full lattice (q = 2 and 1.05), S = {0} u [1,b]; and eta_min(eps, beta) for the smeared density.  [NUM, gap < 1e-10]
usage: exp1b_nopt.py nopt BETA B E1,..   |   exp1b_nopt.py etamin BETA DELTA E1,..
"""
import json
import math
import pathlib
import sys

from flint import arb
from scipy.optimize import brentq

from herglotzor.constrained import U_gapless_closed, predict
from herglotzor.recovery import Omega, Problem, solve_ambiguity

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1"


def nopt(beta, b, es):
    rec = []
    for e in es:
        L, eps = e * math.log(10), f"1e-{e}"
        U, ws = predict([(1.0, b)], beta, L)
        mk = lambda N: Problem([arb(0)], [(arb(1), arb(b))], Omega("matsubara", beta=arb(beta), N=N), ("atom", 0))
        f = OUT / "1b" / f"b{b:g}_beta{beta:g}_e{e:03d}.json"
        full = float(json.loads(f.read_text())["delta"]) if f.exists() else float(solve_ambiguity(mk(None), eps, tol=1e-11).value)
        r, N, ns = {}, 0, beta * ws / 2 / math.pi
        while (2 not in r or 1.05 not in r) and N < 80:
            N += 1
            q = float(solve_ambiguity(mk(N), eps, keys=list(range(N)), tol=1e-10).value) / full
            for t in (2, 1.05):
                if q <= t and t not in r:
                    r[t] = N
        rec.append(dict(beta=beta, b=b, e=e, N2=r.get(2), N105=r.get(1.05), N_sat=ns))
        print(rec[-1], flush=True)
    return rec


def etamin(beta, delta, es, W=60.0):
    rec = []
    for e in es:
        L, eps = e * math.log(10), f"1e-{e}"
        m = int(1.3 * L / math.pi) + 6

        def g(eta):
            P = Problem([], [(arb(-W), arb(W))], Omega("matsubara", beta=arb(beta)), ("lorentz", arb(0), arb(eta)))
            return math.log(float(solve_ambiguity(P, eps, tol=1e-9, max_rounds=9, keys=list(range(m)) + [int(m * 1.5 ** j) + j for j in range(1, 8)]).value)
                            * math.pi * eta / delta)
        a, c = 1e-9, 50.0 / beta
        while c - a > 1e-10:
            mid = (a + c) / 2
            a, c = (mid, c) if U_gapless_closed(mid, beta, L) < math.log(1 / delta) else (a, mid)
        cache = {}

        def gl(t):
            cache[t] = g(math.exp(t))
            return cache[t]
        lo, hi = math.log(0.6 * a), math.log(2.5 * a)
        while gl(lo) < 0:
            lo -= 0.5
        while gl(hi) > 0:
            hi += 0.5
        t = brentq(gl, lo, hi, xtol=2e-4)
        x, gx = math.exp(t), cache.get(t, float("nan"))
        rec.append(dict(beta=beta, delta=delta, e=e, W=W, eta_min=x, residual=gx, beta_eta_min=beta * x, law_U=beta * a,
                        crude_law=math.pi * math.log(1 / delta) / math.log(L)))
        print(rec[-1], flush=True)
    return rec


if __name__ == "__main__":
    mode, beta, x, es = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), list(map(int, sys.argv[4].split(",")))
    r = nopt(beta, x, es) if mode == "nopt" else etamin(beta, x, es)
    (OUT / f"exp1b_{mode}_beta{beta:g}_{x:g}.json").write_text(json.dumps(r, indent=1))
