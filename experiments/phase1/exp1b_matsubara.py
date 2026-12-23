"""Exp 1B: Delta_eps on the full fermionic Matsubara lattice, S = {0} u [1,b] (b may be 'inf').

usage: exp1b_matsubara.py BETA B E1,E2,...   (eps = 10^-E)   -> results/phase1/1b/*.json (one per case)
Each record holds the certified enclosure [ARB] and the parameter-free prediction U [CONJ].
"""
import json
import math
import pathlib
import sys
import time

from flint import arb, ctx

from herglotzor.constrained import predict
from herglotzor.recovery import (Omega, Problem, certify_lower, certify_upper, solve_ambiguity,
                                 working_dps)

OUT = pathlib.Path(__file__).resolve().parents[2] / "results" / "phase1" / "1b"


def initial_keys(ws, beta, L, unbounded):
    n = ws * beta / (2 * math.pi)
    m = max(8, int(1.2 * n) + 3)
    keys, x = list(range(m)), float(m)
    if unbounded:
        # beyond w* the optimal zero density is ~ L * q / w: about one node per ratio (1 + 4/L)
        top, ratio = 10 ** 3 * m, 1 + 5.0 / L
    else:
        top, ratio = 4 * m, 1.3
    while x < top:
        x = max(x * ratio, x + 1)
        keys.append(int(x))
    return keys


def run(beta, b, e, rounds=14, certify=True):
    t0 = time.time()
    L = e * math.log(10)
    U, ws = predict([(1.0, b)], beta, L)
    P = Problem([arb(0)], [(arb(1), None if b is None else arb(b))], Omega("matsubara", beta=arb(beta)), ("atom", 0))
    eps = f"1e-{e}"
    r = solve_ambiguity(P, eps, keys=initial_keys(ws, beta, L, b is None), max_rounds=rounds)
    rec = dict(beta=beta, a=1, b="inf" if b is None else b, eps_exponent=e, delta=r.value.str(25, radius=False),
               rel_gap_num=r.relgap, polished=r.polished, rounds=r.rounds, nodes_in_rule=len(r.keys),
               minus_log_delta=-float(r.value.log()), U=float(U), w_star=float(ws), N_sat=float(ws * beta / 2 / math.pi))
    rec["diff"] = rec["minus_log_delta"] - rec["U"]
    if certify and r.relgap < 1e-9:
        old = ctx.dps
        ctx.dps = working_dps(eps, 1e-15)
        sl = str(max(1e-14, 10 * r.relgap))
        up, lo = certify_upper(P, eps, r, slack=sl), certify_lower(P, eps, r, slack=sl)
        if up is not None and lo is not None:
            rec["certified_lower"], rec["certified_upper"] = lo.lower().str(20, radius=False), up.upper().str(20, radius=False)
            rec["certified_rel_gap"] = float((up.upper() - lo.lower()) / lo.lower())
        ctx.dps = old
    # rule weights eps|gamma_k| relative to Delta: which nodes matter
    rec["rule_nodes"] = [[int(k), float((abs(g) * arb(eps) / r.value))] for k, g in zip(r.keys, r.gamma)]
    rec["seconds"] = round(time.time() - t0, 1)
    return rec


if __name__ == "__main__":
    beta, b = float(sys.argv[1]), (None if sys.argv[2] == "inf" else float(sys.argv[2]))
    OUT.mkdir(parents=True, exist_ok=True)
    for e in map(int, sys.argv[3].split(",")):
        rec = run(beta, b, e)
        (OUT / f"b{sys.argv[2]}_beta{sys.argv[1]}_e{e:03d}.json").write_text(json.dumps(rec, indent=1))
        print({k: v for k, v in rec.items() if k not in ("rule_nodes",)}, flush=True)
