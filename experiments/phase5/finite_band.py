"""Finite bandwidth S = [-W,W] with W = c0 log(1/eps): does the gapless law L^{-p} survive?  Outside the Phase 4 protocol (exploratory).
usage: finite_band.py pair I                    explicit dual pair, I = 0,1,2 (configuration) or check (mass, norm, transform)  [NUM]
       finite_band.py solve BETA ETA E0 C0      certified ambiguities, eps = 1e-2 .. 1e-12                       [ARB]"""
import json
import math
import pathlib
import sys

import mpmath as mp

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "phase5"


class Pair:
    """G = 2 eta h phi on D = C-hat minus [-W,W]; h = zeta^m prod_{k<N} b_{iw_k} b_{-iw_k}, phi = b_{z*} b_{conj z*}/((z-z*)(z-conj z*))."""

    def __init__(s, beta, eta, E0, W, N, m, kappa=0.5):
        s.beta, s.eta, s.z, s.W, s.N, s.m = beta, eta, mp.mpc(E0, eta), mp.mpf(W), N, m
        s.w = [2 * mp.pi / beta * (k + kappa) for k in range(N + 200)]

    def zeta(s, z):                                    # exterior of [-W,W] onto the unit disc, infinity -> 0
        r = mp.sqrt(z - s.W) * mp.sqrt(z + s.W)
        return (z - r) / s.W

    def b(s, z, p):
        a, c = s.zeta(z), s.zeta(p)
        return (a - c) / (1 - a * mp.conj(c))

    def h(s, z):
        return s.zeta(z) ** s.m * mp.fprod(s.b(z, 1j * w) * s.b(z, -1j * w) for w in s.w[:s.N])

    def phi(s, z):
        zb = mp.conj(s.z)
        if abs(z - s.z) < mp.mpf(10) ** (-mp.mp.dps // 2):
            c = s.zeta(s.z)
            d = c / (-mp.sqrt(s.z - s.W) * mp.sqrt(s.z + s.W))      # zeta'(z*)
            return d / (1 - abs(c) ** 2) * s.b(s.z, zb) / (s.z - zb)
        return s.b(z, s.z) * s.b(z, zb) / ((z - s.z) * (z - zb))

    def G(s, z):
        return 2 * s.eta * s.h(z) * s.phi(z)

    def D(s):                                          # pi eta |int F dsigma| = eta |Im G(z*)|
        return s.eta * abs(mp.im(s.G(s.z)))

    def noise(s):                                      # max over the lattice of |G|/2 (nodes 0..N-1 are zeros)
        far = [mp.mpf(2) ** j * s.w[-1] for j in range(1, 12)]
        return max(abs(s.G(1j * w)) for w in s.w[s.N:] + far) / 2


def pair(i):
    mp.mp.dps, rows = 25, []
    if i == "check":
        return check()
    for beta, eta, E0 in (((5.0, 1.0, 0.0), (5.0, 1.0, 1.0), (20.0, 0.5, 0.0))[int(i)],):
        p = beta * eta / math.pi
        x = mp.mpc(eta, -E0) * beta / (2 * mp.pi)
        C = abs(mp.gamma(0.5 + x) / mp.gamma(0.5 - x))
        for c0 in (0.25, 1.0, 4.0):
            for L in (20, 40, 80, 160):
                W, best = c0 * L, (0, 0, 0)
                for N in sorted({max(1, int(L * f)) for f in (0.35, 0.5, 1.0)}):
                    wN = 2 * math.pi / beta * (N + 0.5)
                    m0 = max(2, math.ceil(L / math.asinh(wN / W)))
                    for m in range(max(2, m0 - 3), m0 + 4):
                        P = Pair(beta, eta, E0, W, N, m)
                        d = P.D()
                        if d > best[0] and P.noise() <= mp.exp(-L):
                            best = (d, N, m)
                rows.append(dict(beta=beta, eta=eta, E0=E0, c0=c0, L=L, W=W, D_lower=mp.nstr(best[0], 12), N=best[1], m=best[2],
                                 over_law=float(best[0] * mp.mpf(L) ** p / (C * (math.pi / 2) ** p))))
                print(rows[-1], flush=True)
    (OUT / f"finite_band_pair_{i}.json").write_text(json.dumps(dict(status="exploratory, outside the frozen protocol", rows=rows), indent=1))


def check():
    # independent check of the representation: sigma = -(1/pi) Im G_+ dt has mass 0, total variation <= 2 and Cauchy transform G
    P = Pair(5.0, 1.0, 1.0, 10.0, 3, 5)
    dens = lambda t: -mp.im(P.G(mp.mpc(t, mp.mpf(10) ** -30))) / mp.pi
    pts = [-10, -9.9, -9, -5, -2, 0, 0.5, 1, 1.5, 2, 5, 9, 9.9, 10]
    q = lambda f: mp.quad(lambda th: f(10 * mp.sin(th)) * 10 * mp.cos(th), [mp.asin(mp.mpf(a) / 10) for a in pts])
    z = mp.mpc(0.7, 2.1)
    chk = dict(mass=mp.nstr(q(dens), 5), total_variation=mp.nstr(q(lambda t: abs(dens(t))), 10), cauchy_error=mp.nstr(abs(q(lambda t: dens(t) / (z - t)) - P.G(z)), 5))
    print(chk)
    (OUT / "finite_band_check.json").write_text(json.dumps(dict(status="exploratory, outside the frozen protocol", **chk), indent=1))


def solve(beta, eta, E0, c0):
    from flint import arb, ctx
    from herglotzor.recovery import Omega, Problem, certify_lower, certify_upper, solve_ambiguity, working_dps
    rows, p = [], beta * eta / math.pi
    x = mp.mpc(eta, -E0) * beta / (2 * mp.pi)
    C = float(abs(mp.gamma(0.5 + x) / mp.gamma(0.5 - x)))
    for e in (2, 4, 6, 8, 10, 12):
        L = e * math.log(10)
        W = c0 * L
        P = Problem([], [(arb(-W), arb(W))], Omega("matsubara", beta=arb(beta)), ("lorentz", arb(E0), arb(eta)))
        m = max(6, int(1.3 * L / math.pi) + 3)
        keys, y = list(range(m)), float(m)
        while y * 2 * math.pi / beta < 2 * W and len(keys) < m + 16:
            y = max(y * 1.45, y + 1)
            keys.append(int(y))
        r = solve_ambiguity(P, f"1e-{e}", keys=keys, max_rounds=12)
        old, ctx.dps = ctx.dps, working_dps(f"1e-{e}", 1e-15)
        sl = str(max(1e-14, 10 * r.relgap))
        up, lo = certify_upper(P, f"1e-{e}", r, slack=sl), certify_lower(P, f"1e-{e}", r, slack=sl)
        ok = up is not None and lo is not None
        D = float(r.value * arb.pi() * arb(eta))
        rows.append(dict(e=e, L=L, W=W, D=D, over_law=D * L ** p / (C * (math.pi / 2) ** p), certified=ok,
                         certified_rel_gap=float((up.upper() - lo.lower()) / lo.lower()) if ok else None))
        ctx.dps = old
        print(rows[-1], flush=True)
    name = f"finite_band_beta{beta:g}_eta{eta:g}_E{E0:g}_c{c0:g}.json"
    (OUT / name).write_text(json.dumps(dict(status="exploratory, outside the frozen protocol", beta=beta, eta=eta, E0=E0, c0=c0, rows=rows), indent=1))


if __name__ == "__main__":
    pair(sys.argv[2]) if sys.argv[1] == "pair" else solve(*map(float, sys.argv[2:6]))
