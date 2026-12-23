"""Benchmark 4: verification table at 40-60 digits.  Every row compares two independent computations of the same quantity.

usage: bench4_table.py MODE exponents|constants|residues|gaps [CASE]
exponents   Symm's equation at two resolutions, and elliptic integrals when a closed form exists
constants   C_* by Gamma functions against Richardson extrapolation of N^p q_N; the two potential identities behind Theorems 1 and 3 by quadrature
residues    closed-form residues against contour integrals of the rational rule; constancy of |h| on each band; jump of R
gaps        primal and dual bounds on Delta, both certified in ball arithmetic with slack 1e-45 [ARB]; the rest is [NUM]
"""
import sys
import time

import mpmath as mp
from common import start
from flint import arb, ctx

from herglotzor.gapless import freq, qN
from herglotzor.gapped import Gapped
from herglotzor.multiband import Multiband
from herglotzor.potential import Arcs, band_segments, ray_segment
from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps

mode, part = sys.argv[1:3]
cfg, seed, save = start(mode, "bench4")
DPS = 80
mp.mp.dps = ctx.dps = DPS
rows, t0 = [], time.time()


def row(name, a, b, method, kind="NUM"):
    a, b = mp.mpf(a), mp.mpf(b)
    d = abs(a - b) / max(abs(a), abs(b)) if a or b else mp.mpf(0)
    rows.append(dict(quantity=name, value=mp.nstr(a, 60, strip_zeros=False), check=mp.nstr(b, 60, strip_zeros=False), rel_diff=mp.nstr(d, 3),
                     digits=min(DPS, int(mp.floor(-mp.log10(d)))) if d else DPS, method=method, kind=kind))
    print(f"{name:58s} {mp.nstr(a, 20):>26s}  digits {rows[-1]['digits']}", flush=True)


def zero(name, v, method):
    """A quantity that must vanish."""
    rows.append(dict(quantity=name, value=mp.nstr(v, 3), check="0", rel_diff=mp.nstr(v, 3), digits=min(DPS, int(mp.floor(-mp.log10(v)))) if v else DPS, method=method, kind="NUM"))
    print(f"{name:58s} {mp.nstr(v, 3):>26s}  digits {rows[-1]['digits']}", flush=True)


num = lambda x: mp.mpf(x.mid().str(DPS, radius=False))


def symm(bands, w1, w2, n):
    """(gamma, V): harmonic measure of the window at 0 and equilibrium constant of the condenser."""
    sb, so = band_segments(bands), ray_segment(arb(w1), None if w2 is None else arb(w2))
    A = Arcs(sb + so, n)
    flag = [False] * len(sb) + [True] * len(so)
    g, f = A.harmonic_measure(flag)
    return num(g), 1 / abs(mp.fsum(num(m) for m, o in zip(A.masses(f), flag) if o))


def elliptic_symmetric(a, b, w1, w2):
    """S = +-[a,b], window [w1,w2]: t = z^2 maps to the intervals [a^2,b^2], [-w2^2,-w1^2] and the target to t = 0."""
    a, b, w1, w2 = (mp.mpf(x) ** 2 for x in (a, b, w1, w2))
    m, h = (a - w1) / 2, (a + w1) / 2
    gap = lambda ph: 1 / mp.sqrt((m + h * mp.sin(ph) + w2) * (b - m - h * mp.sin(ph)))
    whole = mp.quad(gap, mp.linspace(-mp.pi / 2, mp.pi / 2, 5))
    m2, h2 = (a + b) / 2, (b - a) / 2
    band = mp.quad(lambda ph: 1 / mp.sqrt((m2 + h2 * mp.sin(ph) + w1) * (m2 + h2 * mp.sin(ph) + w2)), mp.linspace(-mp.pi / 2, mp.pi / 2, 5))
    return mp.quad(gap, mp.linspace(mp.asin(-m / h), mp.pi / 2, 5)) / whole, mp.pi * whole / (2 * band)


def elliptic_one_band(a, b, w):
    """BO_Big, Theorem 13 (known result): S = {0} u [a,b], Omega = +-i[w, infinity)."""
    a, b, w = map(mp.mpf, (a, b, w))
    ta, tb = a / mp.sqrt(a * a + w * w), b / mp.sqrt(b * b + w * w)
    lam = (1 + ta) * (1 - tb) / ((1 - ta) * (1 + tb))
    return mp.ellipf(mp.asin(mp.sqrt(ta * (1 + tb) / (tb * (1 + ta)))), lam) / mp.ellipk(lam)


def exponents():
    n1, n2 = cfg["n"]
    for c in cfg["symmetric"]:
        s, ex = symm([(-c["b"], -c["a"]), (c["a"], c["b"])], c["w1"], c["w2"], n2), elliptic_symmetric(**c)
        tag = "+-[{a},{b}], window [{w1},{w2}]".format(**c)
        row(f"gamma, {tag}", ex[0], s[0], "elliptic integral / Symm")
        row(f"V, {tag}", ex[1], s[1], "elliptic integral / Symm")
    for a, b, w in cfg["one_band"]:
        row(f"gamma, [{a},{b}], window [{w},inf)", elliptic_one_band(a, b, w), symm([(a, b)], w, None, n2 + 60)[0], "elliptic (BO_Big Thm 13) / Symm")
    for name, c in cfg["other"].items():
        u, v = symm(c["bands"], *c["window"], n1), symm(c["bands"], *c["window"], n2)
        row(f"gamma, {name}", v[0], u[0], f"Symm, n = {n2} / {n1} (same method, two resolutions)")
        row(f"V, {name}", v[1], u[1], f"Symm, n = {n2} / {n1} (same method, two resolutions)")


def split(f, pts):
    return mp.fsum(mp.quad(f, [a, b]) for a, b in zip(pts, pts[1:]))


def constants():
    n0, levels = cfg["N0"]
    for c in cfg["gapless"]:
        beta, eta, E0 = (mp.mpf(c[k]) for k in ("beta", "eta", "E0"))
        x, p, z = beta / (2 * mp.pi) * mp.mpc(eta, -E0), beta * eta / mp.pi, mp.mpc(E0, eta)
        half = mp.mpf(1) / 2
        T, q, k = [], mp.mpf(1), 0
        for j in range(levels):
            while k < n0 * 2 ** j:
                w = 2 * mp.pi / beta * (k + half)
                q *= abs((z - 1j * w) / (z + 1j * w))
                k += 1
            T.append(q * mp.mpf(k) ** p)
        for m in range(1, levels):                                       # error expansion in powers of 1/N
            T = [(2 ** m * b - a) / (2 ** m - 1) for a, b in zip(T, T[1:])]
        C = abs(mp.gamma(half + x) / mp.gamma(half - x))
        tag = "beta={beta}, eta={eta}, E0={E0}".format(**c)
        row(f"C_*, {tag}", C, T[0], f"Gamma functions / extrapolated product, {k} factors")
        N = 12
        row(f"q_12, {tag}", abs(mp.gamma(N + half - x) * mp.gamma(half + x) / mp.gamma(N + half + x) / mp.gamma(half - x)), qN(beta, eta, E0, N), "Gamma functions / product")
        row(f"limit constant of L^p D, {tag}", C * (mp.pi / 2) ** p, T[0] * mp.exp(p * (mp.log(mp.pi) - 2 / mp.pi * mp.quad(lambda t: t * mp.cot(t), [0, mp.pi / 2]))),
            "closed form / extrapolated product and quadrature")
    for y in (mp.mpf("0.4"), mp.mpf("1.5")):
        rho = lambda w: mp.mpf(1) if w <= 1 else 2 / mp.pi * mp.asin(1 / w)
        f = lambda w: mp.log(abs((y + w) / (y - w))) * rho(w)
        v = split(f, sorted({mp.mpf(0), mp.mpf(1), y, mp.mpf(2)})) + split(lambda u: f(1 / u) / u ** 2, [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(1) / 2])
        c = min(y, 1)
        row(f"Lemma 1.5, y={mp.nstr(y, 3)}", 2 * (c * mp.acosh(1 / c) + mp.asin(c)), v, "closed form / quadrature")
        s = mp.sqrt(y)
        phi = lambda w: 2 * (w - mp.sqrt(max(w * w - 1, 0)))
        f = lambda w: mp.log(abs((s + w) / (s - w))) * phi(w)
        g = lambda u: mp.log(abs((1 + s * u) / (1 - s * u))) / u * 2 / (1 + mp.sqrt(1 - u * u)) if u else 2 * s
        v = split(f, sorted({mp.mpf(0), mp.mpf(1), s, mp.mpf(2)})) + split(g, [mp.mpf(0), mp.mpf(1) / 4, mp.mpf(1) / 2])
        c = min(s, 1)
        row(f"Lemma 3.1, y={mp.nstr(y, 3)}", mp.pi * (c * mp.sqrt(1 - c * c) + mp.asin(c)), v, "closed form / quadrature")


def contour(f, z, r, m=160):
    return mp.fsum(f(z + r * mp.expjpi(mp.mpf(2) * i / m)) * r * mp.expjpi(mp.mpf(2) * i / m) for i in range(m)) / m


def residues(case):
    if case in ("gapless", "gapped"):
        om = [mp.mpf(x) for x in ("0.6", "1.9", "4")]
        if case == "gapless":
            B = lambda z: mp.fprod((z - 1j * w) / (z + 1j * w) for w in om)
            for k, w in enumerate(om):
                closed = 2 * w * mp.fprod((w + v) / abs(w - v) for v in om if v != w)
                row(f"1/|B'(i w_{k})|, frequencies 0.6, 1.9, 4", closed, abs(contour(lambda z: 1 / B(z), 1j * w, mp.mpf("0.2"))), "product / contour integral")
            return
        for K, tag in ((Gapped("ray", 1), "[1,inf)"), (Gapped("two", 1), "|r|>=1"), (Gapped("band", 1, 3), "[1,3]")):
            R = lambda z: K.h(z, om) + 1 / K.h(z, om)
            for k, w in enumerate(om):
                row(f"residue of h+1/h at i w_{k}, {tag}", K.residue(k, om), abs(contour(R, 1j * w, mp.mpf("0.15"))), "closed form / contour integral")
        return
    c = cfg["symmetric"][0] if case == "symmetric" else next(iter(cfg["other"].values()))
    bands = [(-c["b"], -c["a"]), (c["a"], c["b"])] if case == "symmetric" else c["bands"]
    zs = [mp.mpf(1), mp.mpf(3)][:cfg["zeros"]]
    H = Multiband(bands, [s * 1j * x for x in zs for s in (1, -1)], (len(zs), len(zs)), cfg["modes"])
    pts = [(k, mp.mpf(p)) for k in (0, 1) for p in ("0.3", "1.1", "2.9")]
    zero(f"|log|h| - c_k| on the bands, {case}", max(abs(mp.log(abs(H.h(None, p))) - H.c[p[0]]) for p in pts), "definition")
    zero(f"jump of R across the bands, {case}", max(abs(H.R(None, (k, p)) - H.R(None, (k, -p))) for k, p in pts), "definition")
    for j, w in enumerate(zs):
        v = contour(H.R, 1j * w, mp.mpf("0.1"), 48)
        row(f"residue of R at i {mp.nstr(w, 3)}, {case} (modulus)", abs(1 / H.dh(2 * j)), abs(v), "1/h' / contour integral")


def gaps(case):
    B = lambda *b: [(arb(x), arb(y) if y is not None else None) for x, y in b]
    lattice = lambda beta, N=None: Omega("matsubara", beta=arb(beta), N=N)
    window = lambda w: Omega("ray", w1=arb(w[0]), w2=arb(w[1]))
    other = list(cfg["other"].values())
    g = cfg["gapless"][0]
    P = {"gapless": lambda: Problem([], B((-8, 8)), lattice(g["beta"], 32), ("lorentz", arb(g["E0"]), arb(g["eta"]))),
         "band": lambda: Problem([arb(0)], B((1, 3)), lattice(4), ("atom", 0)),
         "two": lambda: Problem([arb(0)], B((-3, -1), (1, 3)), lattice(4), ("atom", 0)),
         "ray": lambda: Problem([arb(0)], B((1, None)), lattice(4), ("atom", 0)),
         "window": lambda: Problem([arb(0)], B(*other[0]["bands"]), window(other[0]["window"]), ("atom", 0)),
         "window_2": lambda: Problem([arb(0)], B(*other[-1]["bands"]), window(other[-1]["window"]), ("atom", 0))}[case]()
    for e in cfg["e"]:
        eps = f"1e-{e}"
        # a spectrum symmetric about 0 makes the Newton system singular: there the interior point itself is run to 1e-55
        r = solve_ambiguity(P, eps, tol=1e-50, max_rounds=30, iptol=1e-55 if case == "two" else 1e-13)
        old, ctx.dps = ctx.dps, working_dps(eps, 1e-50)
        up, lo = certify_upper(P, eps, r, slack="1e-45"), certify_lower(P, eps, r, slack="1e-45")
        if up is None or lo is None:
            rows.append(dict(quantity=f"Delta, {case}, eps=1e-{e}", value=r.value.str(30, radius=False), check=None, rel_diff=f"{r.relgap:.3g}", digits=0, method="no certificate", kind="NUM"))
            print(rows[-1], flush=True)
        else:
            row(f"Delta, {case}, eps=1e-{e}", up.upper().str(DPS, radius=False), lo.lower().str(DPS, radius=False), "certified upper bound / certified lower bound", "ARB")
        ctx.dps = old


name = "_".join(sys.argv[2:])
{"exponents": exponents, "constants": constants, "residues": residues, "gaps": gaps}[part](*sys.argv[3:])
save(name, dict(rows=rows, seconds=round(time.time() - t0, 1)))
print(name, round(time.time() - t0, 1), "s", flush=True)
