"""Exp 1B-B3: smeared density A_eta(E0) from the Matsubara lattice, gapless S = [-W,W].

usage: exp1b_smeared.py BETA ETA E0 W E1,E2,...
Compares -log(pi eta Delta_eps) (Delta normalised by the maximum 1/(pi eta) of the kernel) with the
closed gapless law for S = R (meaningful when W >> 2L/beta) and records the certified enclosure.
"""
import json
import math
import pathlib
import sys
import time

from flint import arb, ctx

from herglotzor.constrained import U_gapless, predict_even
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1" / "1b_smeared"

if __name__ == "__main__":
    beta, eta, E0, W = map(float, sys.argv[1:5])
    OUT.mkdir(parents=True, exist_ok=True)
    for e in map(int, sys.argv[5].split(",")):
        t0 = time.time()
        L = e * math.log(10)
        ws = 2 * L / beta
        UR = L if (E0 == 0 and ws <= eta) else float(U_gapless(eta, beta, L, E0))
        U = float(predict_even((0.0, W * W), -eta * eta, beta, L)[0]) if E0 == 0 else UR
        P = Problem([], [(arb(-W), arb(W))], Omega("matsubara", beta=arb(beta)), ("lorentz", arb(E0), arb(eta)))
        eps = f"1e-{e}"
        m = max(6, int(1.3 * L / math.pi) + 3)
        keys, x = list(range(m)), float(m)
        while x * 2 * math.pi / beta < 2 * W and len(keys) < m + 16:
            x = max(x * 1.45, x + 1)
            keys.append(int(x))
        r = solve_ambiguity(P, eps, keys=keys, max_rounds=12)
        rec = dict(beta=beta, eta=eta, E0=E0, W=W, eps_exponent=e, delta=r.value.str(25, radius=False),
                   delta_normalised=float(r.value * arb.pi() * arb(eta)), rel_gap_num=r.relgap, polished=r.polished,
                   rounds=r.rounds, nodes_in_rule=len(r.keys), U=U, U_R=UR, N_sat_R=L / math.pi)
        rec["minus_log"] = -math.log(rec["delta_normalised"])
        rec["diff"] = rec["minus_log"] - U
        if r.relgap < 1e-9:
            old = ctx.dps
            ctx.dps = working_dps(eps, 1e-15)
            sl = str(max(1e-14, 10 * r.relgap))
            up, lo = certify_upper(P, eps, r, slack=sl), certify_lower(P, eps, r, slack=sl)
            if up is not None and lo is not None:
                rec["certified_lower"], rec["certified_upper"] = lo.lower().str(20, radius=False), up.upper().str(20, radius=False)
                rec["certified_rel_gap"] = float((up.upper() - lo.lower()) / lo.lower())
            ctx.dps = old
        rec["rule_nodes"] = [[int(k), float((abs(g) * arb(eps) / r.value))] for k, g in zip(r.keys, r.gamma)]
        rec["seconds"] = round(time.time() - t0, 1)
        name = f"beta{sys.argv[1]}_eta{sys.argv[2]}_E{sys.argv[3]}_W{sys.argv[4]}_e{e:03d}.json"
        (OUT / name).write_text(json.dumps(rec, indent=1))
        print({k: v for k, v in rec.items() if k not in ("rule_nodes",)}, flush=True)
