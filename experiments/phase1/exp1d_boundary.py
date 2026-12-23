"""Exp 1D (control): best pair of nodes restricted to the boundary line Im z = 1, by a global grid in (x1,x2)
plus local refinement, against the free optimum of exp1d_twodim.py restarted from its best point.  [NUM]
usage: exp1d_boundary.py CASE E1,E2,...
"""
import json
import pathlib
import sys
import time

import numpy as np
from exp1d_twodim import OUT, value
from scipy.optimize import minimize

if __name__ == "__main__":
    case = sys.argv[1]
    for e in map(int, sys.argv[2].split(",")):
        t0 = time.time()
        g = np.array([-6, -4, -3, -2.2, -1.6, -1.2, -.9, -.6, -.4, -.2, 0, .2, .4, .6, .9, 1.2, 1.6, 2.2, 3, 4, 6.])
        vals = sorted(((value(case, e, [x, 0, y, 0]), x, y) for i, x in enumerate(g) for y in g[i + 1:]), reverse=True)
        bd = max((minimize(lambda v: -value(case, e, [v[0], 0, v[1], 0]), v[1:], method="Nelder-Mead", options=dict(maxfev=90, xatol=1e-5, fatol=1e-9))
                  for v in vals[:4:2]), key=lambda r: -r.fun)
        free = json.loads((OUT / f"{case}_n2_e{e}.json").read_text())["best"]["nodes"]
        fr = minimize(lambda v: -value(case, e, v), [w for x, y in free for w in (x, y - 1)], method="Nelder-Mead",
                      options=dict(maxfev=220, xatol=1e-5, fatol=1e-9))
        xy = np.reshape(fr.x, (-1, 2))
        rec = dict(case=case, eps_exponent=e, boundary_minus_log=-float(bd.fun), boundary_nodes=[float(x) for x in bd.x],
                   free_minus_log=-float(fr.fun), free_nodes=[[float(x), 1 + abs(float(y))] for x, y in xy], seconds=round(time.time() - t0, 1))
        (OUT / f"{case}_n2_e{e}_boundary.json").write_text(json.dumps(rec, indent=1))
        print(rec, flush=True)
