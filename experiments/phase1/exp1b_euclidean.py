"""Exp 1B-B2: Euclidean-time data G(tau)=int e^{-tau r}/(1+e^{-beta r}) dmu, tau in [0,T], |noise|<=eps,
S={0} u [1,oo).  Grid LP in tau and r (two refinements are reported: the discretisation error is their
difference), compared with the closed law U_halfline_closed(a, T, L), i.e. beta -> T.  [NUM]
usage: exp1b_euclidean.py BETA T E1,E2,...      (BETA=0: pure Laplace kernel e^{-tau r})
Caveat: with the fermionic kernel and the sum rule mu(S)=1, G(beta)=1-G(0), so data on [0,T] with
T<beta silently contain the point tau=beta as well.  The pure kernel isolates the window [0,T].
"""
import json
import math
import pathlib
import sys

from flint import arb, arb_mat, ctx

from herglotzor.constrained import U_halfline_closed
from herglotzor.socp import solve

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1" / "1b_euclidean"


def delta(beta, T, e, nt, nr):
    ctx.dps = 60 + 4 * e
    pi = arb.pi()
    taus = [(arb(T) / 2 * (1 - (pi * i / (nt - 1)).cos())).mid() for i in range(nt)]
    lo, hi = math.log(1e-3), math.log(60.0 * nt * nt / T)
    rs = [arb(1)] + [(1 + arb(lo + (hi - lo) * i / (nr - 1)).exp()).mid() for i in range(nr)]
    rows = [[arb(1)] + [arb(1) / 2 if beta else arb(1)] * nt]
    for r in rs:
        d = 1 / (1 + (-arb(beta) * r).exp()) if beta else arb(1)
        rows.append([arb(1)] + [((-t * r).exp() * d).mid() for t in taus])
    rows.append([arb(1)] + [arb(1) if i == 0 else arb(0) for i in range(nt)])      # r = oo: only tau = 0 sees it
    F = [arb(1)] + [arb(0)] * (len(rows) - 1)
    s = solve(arb_mat(rows).mid(), F, [([1 + j], arb(f"1e-{e}")) for j in range(nt)], reltol=arb("1e-12"))
    return 2 * s.value


if __name__ == "__main__":
    beta, T = float(sys.argv[1]), float(sys.argv[2])
    OUT.mkdir(parents=True, exist_ok=True)
    for e in map(int, sys.argv[3].split(",")):
        d1, d2 = (float(delta(beta, T, e, nt, nr)) for nt, nr in ((22 + e, 90), (32 + 2 * e, 150)))
        L = e * math.log(10)
        U = U_halfline_closed(1.0, T, L)[0]
        rec = dict(beta=beta, T=T, eps_exponent=e, delta_coarse=d1, delta_fine=d2, minus_log=-math.log(d2), U_T=U, diff=-math.log(d2) - U,
                   U_matsubara=U_halfline_closed(1.0, beta, L)[0] if beta else None)
        (OUT / f"beta{sys.argv[1]}_T{sys.argv[2]}_e{e:03d}.json").write_text(json.dumps(rec, indent=1))
        print(rec, flush=True)
