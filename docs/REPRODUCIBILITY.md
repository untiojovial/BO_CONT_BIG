# Reproducibility

Everything in Section 7 of the manuscript is produced by the commands below. Run them from the root of the repository.

## Machine and versions

| | |
|---|---|
| Machine | virtual machine, 4 cores of an Intel Xeon at 2.10 GHz, 15 GB of memory, Linux 6.18; no GPU |
| Python | 3.13.18; numpy 2.5.5, scipy 1.18.1, cvxpy 1.10.0, clarabel 0.11.1, python-flint 0.9.0, mpmath 1.4.1, matplotlib 3.11.2 |
| Lean | 4.20.0, Mathlib 4.20.0 (`c211948581bde9846a99e32d97a03f0d5307c31e`) |
| LaTeX | pdfTeX 1.40.25, TeX Live 2023 |

```bash
uv venv .venv && uv pip install -p .venv -e '.[test,plots]'
export OPENBLAS_NUM_THREADS=1
```

## Which command makes what

| In the manuscript | Records | Command | Time |
|---|---|---|---|
| Benchmarks 1–4 and all their tables | `results/phase4/` | `experiments/phase4/run.sh final 4` (stops if the protocol or the code differ from the frozen ones) | 18 min |
| "The lattice law": comparison with Theorem 3.4 and the limit law | `results/phase2/t1_check.json`, from the certified values in `results/phase1/` | `python experiments/phase2/t1_check.py` | seconds |
| Half-line law, interval of the difference | `results/phase2/t3_bounds_ray.json` | `python experiments/phase2/t3_bounds.py ray` | under a minute |
| Finite bandwidth | `results/phase5/finite_band_*.json` | `python experiments/phase5/finite_band.py solve BETA ETA E0 C0` for the three configurations in the file names | minutes |
| Random noise | `results/phase5/random_noise.json` | `python experiments/phase5/random_noise.py` | 30 s |
| Numbers and table bodies in the text | `paper/generated/` | `python paper/make_macros.py` | 1 s |
| Figures 1–6 | `paper/figures/` | `python paper/make_figures.py` | seconds |
| Appendix B | `lean/` | `cd lean && lake exe cache get && CLEAN=1 ./verify.sh` | about 3 min after the cache |
| The PDF | `paper/main.pdf` | `cd paper && latexmk -pdf main.tex` | 5 s |

Phase 4 was run under a protocol fixed beforehand (`docs/PROTOCOL_EXPERIMENTS.md`, one amendment). The runs on finite bandwidth and random noise came later and are exploratory; the text says so.

## Checks

```bash
python experiments/phase4/common.py check      # protocol and code unchanged since they were frozen
python paper/check_numbers.py                  # every number in the text comes from the records
python paper/quality_gate.py --full            # the whole manuscript, see docs/QUALITY_GATE.md
python -m pytest -q
```

A value called *certified* in the text is enclosed by an exact dual pair and rule evaluated in ball arithmetic. The remaining numbers are floating-point.
