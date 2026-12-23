"""Exp 1B-B1 (two symmetric bands): S = {0} u [-W,-1] u [1,W], fermionic lattice.
usage: exp1b_twosided.py BETA W E1,E2,...      prediction: predict_even((1,W^2), 0, beta, L)."""
import json
import math
import pathlib
import sys
import time

from flint import arb, ctx

from herglotzor.constrained import predict_even
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1" / "1b_twosided"

if __name__ == "__main__":
    beta, W = float(sys.argv[1]), float(sys.argv[2])
    OUT.mkdir(parents=True, exist_ok=True)
    for e in map(int, sys.argv[3].split(",")):
        t0 = time.time()
        L = e * math.log(10)
        U, ws = predict_even((1.0, W * W), 0.0, beta, L)
        P = Problem([arb(0)], [(arb(-W), arb(-1)), (arb(1), arb(W))], Omega("matsubara", beta=arb(beta)), ("atom", 0))
        m = max(8, int(1.2 * ws * beta / 2 / math.pi) + 3)
        keys, x = list(range(m)), float(m)
        while x < 4 * m:
            x = max(1.3 * x, x + 1)
            keys.append(int(x))
        eps = f"1e-{e}"
        r = solve_ambiguity(P, eps, keys=keys, max_rounds=14)
        rec = dict(beta=beta, W=W, eps_exponent=e, delta=r.value.str(25, radius=False), rel_gap_num=r.relgap, polished=r.polished,
                   minus_log_delta=-float(r.value.log()), U=float(U), w_star=float(ws), nodes_in_rule=len(r.keys))
        rec["diff"] = rec["minus_log_delta"] - rec["U"]
        old, ctx.dps = ctx.dps, working_dps(eps, 1e-15)
        if r.relgap < 1e-9:
            sl = str(max(1e-14, 10 * r.relgap))
            up, lo = certify_upper(P, eps, r, slack=sl), certify_lower(P, eps, r, slack=sl)
            if up is not None and lo is not None:
                rec["certified_lower"], rec["certified_upper"] = lo.lower().str(20, radius=False), up.upper().str(20, radius=False)
                rec["certified_rel_gap"] = float((up.upper() - lo.lower()) / lo.lower())
        ctx.dps = old
        rec["seconds"] = round(time.time() - t0, 1)
        (OUT / f"beta{sys.argv[1]}_W{sys.argv[2]}_e{e:03d}.json").write_text(json.dumps(rec, indent=1))
        print(rec, flush=True)
