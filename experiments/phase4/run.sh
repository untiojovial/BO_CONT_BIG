#!/bin/sh
# usage: run.sh pilot|final [parallel jobs]    Runs the four benchmarks and then the summary, which also evaluates the frozen criteria.
set -e
cd "$(dirname "$0")/../.."
MODE=$1
PY=${PYTHON:-.venv/bin/python}
export OPENBLAS_NUM_THREADS=1
[ "$MODE" = final ] && $PY experiments/phase4/common.py check
$PY - "$MODE" <<'PYEOF' | tr '\n' '\0' | xargs -0 -P "${2:-4}" -I{} sh -c "$PY experiments/phase4/{} || echo 'FAILED {}'"
import sys
sys.path.insert(0, "experiments/phase4")
from common import CONFIG
m = sys.argv[1]
c = CONFIG[m]
b1, b2, b3, b4 = (c[f"bench{i}"] for i in (1, 2, 3, 4))
jobs = [f"bench2_matsubara.py {m} {s} {i}" for i in reversed(range(len(b2["eps"]))) for s in b2["spectra"]]
jobs += [f"bench3_matrix.py {m} angles {i}" for i in range(len(b3["theta"]))]
jobs += [f"bench1_multiband.py {m} {k} {e}" for e in reversed(b1["e"]) for k in b1["cases"]]
jobs += [f"bench3_matrix.py {m} sdp {i}" for i in range(len(b3["theta"]))] + [f"bench3_matrix.py {m} offdiag"]
jobs += [f"bench4_table.py {m} exponents", f"bench4_table.py {m} constants"]
jobs += [f"bench4_table.py {m} residues {k}" for k in ("symmetric", "other", "gapped", "gapless")] + [f"bench4_table.py {m} gaps {k}" for k in b4["gaps"]]
print("\n".join(jobs), end="\n")
PYEOF
$PY experiments/phase4/summarise.py "$MODE"
