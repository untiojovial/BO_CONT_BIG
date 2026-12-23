"""Shared by the Phase 4 benchmarks: configurations, freeze check, output.

Every script takes MODE = pilot | final.  Pilot runs use other parameters and seeds and write to results/phase4_pilot (not evidence).
Final runs refuse to start unless docs/PROTOCOL_EXPERIMENTS.md and all the code below match experiments/phase4/FREEZE.json.
    python experiments/phase4/common.py freeze     write FREEZE.json (once, before the final runs)
    python experiments/phase4/common.py check      verify it
"""
import datetime
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FREEZE = pathlib.Path(__file__).with_name("FREEZE.json")

CONFIG = {
    "pilot": dict(
        seed=1,
        bench1=dict(cases={"pilot": dict(bands=[(-3, -1), (1.5, 2.5)], window=(1, 5), Z=0.3),
                           "pilot_sym": dict(bands=[(-2.5, -1), (1, 2.5)], window=(1, 5), Z=0.3)}, e=[2, 4, 6, 11], draws=200),
        bench2=dict(N=32, eps=[1e-3], draws=20, wide=100.0, points=4, spectra={
            "bw": dict(S=(-9.0, 9.0), beta=7.0, eta=0.6, E=(-2.0, 2.0), Er=-0.5, Gamma=0.8),
            "hubbard": dict(S=(-3.0, 3.0), beta=15.0, eta=0.6, E=(-2.0, 2.0), bands=[(-1.4, 0.9, 0.4), (1.1, 0.7, 0.6)]),
            "qcd": dict(S=(0.4, 2.5), beta=36.0, eta=0.12, E=(0.4, 1.3), m=0.55, th=0.75, Er=0.95, Gamma=0.12, Z=0.3, cont=0.5)}),
        bench3=dict(S1=(1, 2.5), S2=(-3, -1.5), window=(1, 5), e=[2, 4], theta=[1.0, 0.2], draws=50, sdp=[2], demo=dict(theta=0.8, Z=(0.3, 0.1))),
        bench4=dict(n=(130, 170), modes=80, zeros=2, e=[4], N0=(32, 14), gapless=[dict(beta=6, eta=0.75, E0=0.25)],
                    symmetric=[dict(a=1, b=2, w1=1, w2=3)], one_band=[(1, 4, 1)], other={"pilot": dict(bands=[(-3, -1), (1.5, 2.5)], window=(1, 5))},
                    gaps=["band", "window", "ray"])),
    "final": dict(
        seed=20261223,
        bench1=dict(cases={"half_filled": dict(bands=[(-3, -1), (1, 3)], window=(0.5, 6), Z=0.2),
                           "doped": dict(bands=[(-3.5, -1.5), (0.8, 2.8)], window=(0.5, 6), Z=0.2)}, e=list(range(2, 13)), draws=1000),
        bench2=dict(N=32, eps=[1e-2, 1e-4, 1e-6], draws=200, wide=100.0, points=17, spectra={
            "bw": dict(S=(-12.0, 12.0), beta=10.0, eta=0.4, E=(-3.0, 3.0), Er=0.8, Gamma=0.5),
            "hubbard": dict(S=(-4.0, 4.0), beta=20.0, eta=0.3, E=(-3.5, 3.5), bands=[(-1.8, 1.0, 0.45), (2.2, 1.0, 0.55)]),
            "qcd": dict(S=(0.3, 3.0), beta=48.0, eta=0.08, E=(0.3, 1.5), m=0.45, th=0.6, Er=0.75, Gamma=0.10, Z=0.35, cont=0.6)}),
        bench3=dict(S1=(1, 2), S2=(-2.5, -1.25), window=(1, 4), e=list(range(2, 13)), theta=[1.5707963267948966, 0.3, 0.05], draws=500,
                    sdp=[1, 2, 3, 4], demo=dict(theta=0.6, Z=(0.25, 0.1))),
        bench4=dict(n=(130, 170), modes=80, zeros=2, e=[4, 8], N0=(32, 14),
                    gapless=[dict(beta=8, eta=0.5, E0=0.75), dict(beta=20, eta=0.25, E0=0), dict(beta=5, eta=1, E0=-2.5)],
                    symmetric=[dict(a=1, b=3, w1=0.5, w2=6), dict(a=1, b=2, w1=1, w2=4)], one_band=[(1, 5, 1), (0.5, 3, 2)],
                    other={"doped": dict(bands=[(-3.5, -1.5), (0.8, 2.8)], window=(0.5, 6)), "rotated_union": dict(bands=[(-2.5, -1.25), (1, 2)], window=(1, 4))},
                    gaps=["gapless", "band", "two", "ray", "window", "window_2"])),
}


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def frozen_files():
    code = sorted(pathlib.Path(__file__).parent.glob("*.py")) + sorted((ROOT / "src" / "herglotzor").glob("*.py"))
    return [ROOT / "docs" / "PROTOCOL_EXPERIMENTS.md"] + code


def check():
    rec = json.loads(FREEZE.read_text())
    now = {str(p.relative_to(ROOT)): sha(p) for p in frozen_files()}
    bad = sorted(k for k in set(now) | set(rec["sha256"]) if now.get(k) != rec["sha256"].get(k))
    if bad:
        sys.exit(f"frozen files changed: {bad}")
    return rec["sha256"]["docs/PROTOCOL_EXPERIMENTS.md"]


def start(mode, bench):
    """(configuration of the benchmark, seed, function that saves a record)."""
    proto = check() if mode == "final" else None
    out = ROOT / "results" / ("phase4" if mode == "final" else "phase4_pilot") / bench
    out.mkdir(parents=True, exist_ok=True)

    def save(name, rec):
        rec = dict(mode=mode, protocol_sha256=proto, seed=CONFIG[mode]["seed"], **rec)
        (out / f"{name}.json").write_text(json.dumps(rec, indent=1))
    return CONFIG[mode][bench], CONFIG[mode]["seed"], save


if __name__ == "__main__":
    if sys.argv[1] == "freeze":
        if FREEZE.exists():
            sys.exit("already frozen; an amendment needs a new entry in the protocol and the removal of FREEZE.json by hand")
        FREEZE.write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                                          sha256={str(p.relative_to(ROOT)): sha(p) for p in frozen_files()}), indent=1) + "\n")
    print("OK protocol", check())
