"""Constrained equilibrium predictor U(L; beta, S_bg) for log(1/Delta_eps) on the Matsubara grid.

Heuristic principle tested in Phase 1 [CONJ]: zeros can be spent at most once per lattice node, so
the zero-counting measure nu on the imaginary axis obeys nu <= (beta/2pi) dw.  The minimal potential
is u = nu-potential with nu saturated for |w| < w* and u = L for |w| >= w*:

    U(L) = min_{w*>=0} [ L * H_{w*}(r0) + (beta/pi) int_0^{w*} g_{w*}(r0, i w) dw ],

H_{w*}: harmonic measure of {|Im z|>=w*} and g_{w*}: Green function, both in C^ \\ (S_bg u {|w|>=w*}).
Double precision (numpy).  r0 = 0 throughout.
"""
from __future__ import annotations

import math

import numpy as np

_GX, _GW = np.polynomial.legendre.leggauss(80)


def _arcs(segs, n):
    t, wt, blocks = [], [], []
    for (p, q), m in zip(segs, n):
        th = np.pi * (2 * np.arange(m) + 1) / (2 * m)
        x = np.cos(th)
        t.append((p + q) / 2 + (q - p) / 2 * x)
        wt.append(np.full(m, np.pi / m))
        k = np.arange(1, m)
        C = np.cos(np.outer(th, k))
        blocks.append((np.log(abs(q - p) / 4) - (C * (2 / k)) @ C.T) * np.pi / m)
    T, W = np.concatenate(t), np.concatenate(wt)
    N = len(T)
    A = np.zeros((N, N))
    o = 0
    with np.errstate(divide="ignore"):
        A[:] = np.log(np.abs(T[:, None] - T[None, :]) + np.eye(N)) * W[None, :]
    for B in blocks:
        m = len(B)
        A[o:o + m, o:o + m] = B
        o += m
    return T, W, A


def U_bounded(bands, beta, L, ws, n=None, nodes=None):
    """Value of the functional at cut-off w* = ws for bounded bands (list of (a,b), 0 outside)."""
    segs = [(complex(1 / a), complex(1 / b)) for a, b in bands] + [(-1j / ws, 1j / ws)]
    if n is None:
        d = min(min(abs(1 / a), abs(1 / b)) for a, b in bands)
        n = [int(min(300, 24 + 7 * max(1, abs(1 / a - 1 / b) / 2 / d))) for a, b in bands]
        n.append(int(min(420, 24 + 7 * (1 / ws) / d)))
    T, W, A = _arcs(segs, n)
    N = len(T)
    M = np.zeros((N + 1, N + 1))
    M[:N, :N], M[:N, N], M[N, :N] = A, 1, W
    rhs = np.zeros((N + 1, 2))
    no = N - n[-1]
    rhs[no:N, 0] = 1            # u = c + int log dnu (sign absorbed in nu)
    rhs[N, 1] = 1
    s = np.linalg.solve(M, rhs)
    gam, V, f = s[N, 0], s[N, 1], s[:N, 1]
    g = lambda w: V + np.log(np.abs((-1j / w)[:, None] - T[None, :])) @ (W * f)
    if nodes is not None:
        wk = (2 * np.arange(nodes) + 1) * np.pi / beta
        return L * gam + 2 * g(wk).sum()
    # w = ws * s^2(3-2s): softens the log at 0 and the square root at ws
    x = (_GX + 1) / 2
    y = x * x * (3 - 2 * x)
    y2 = y * y * (3 - 2 * y)
    jac = 6 * x * (1 - x) * 6 * y * (1 - y)
    I = np.sum(_GW / 2 * jac * g(ws * y2)) * ws
    return L * gam + beta / np.pi * I


def U_halfline(a, beta, L, ws, nodes=None):
    """S_bg = [a, oo): explicit conformal map (t=z^2, m=t/(t+w*^2), p=sqrt m, y=(p-pa)/(p+1), xi=sqrt y)."""
    pa = a / math.hypot(a, ws)
    H = 2 / math.pi * math.atan(math.sqrt(2 * pa / (1 - pa)))
    x0 = 1j * math.sqrt(pa)

    def g(w):
        p = 1j * w / np.sqrt(ws * ws - w * w)
        xi = np.sqrt((p - pa) / (p + 1))
        return np.log(np.abs((xi - np.conj(x0)) / (xi - x0)))
    if nodes is not None:
        wk = (2 * np.arange(nodes) + 1) * np.pi / beta
        return L * H + 2 * g(wk).sum()
    x = (_GX + 1) / 2
    y = x * x * (3 - 2 * x)
    y2 = y * y * (3 - 2 * y)
    jac = 6 * x * (1 - x) * 6 * y * (1 - y)
    return L * H + beta / np.pi * np.sum(_GW / 2 * jac * g(ws * y2)) * ws


def minimise(fun, lo, hi, tol=1e-8):
    a, b = math.log(lo), math.log(hi)
    r = (math.sqrt(5) - 1) / 2
    f = lambda s: fun(math.exp(s))
    c, d = b - r * (b - a), a + r * (b - a)
    fc, fd = f(c), f(d)
    while b - a > tol:
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - r * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + r * (b - a)
            fd = f(d)
    s = (a + b) / 2
    return f(s), math.exp(s)


def _bracketed(fun, x0, tol):
    """Minimise a unimodal function of log w* starting from the guess x0."""
    f = lambda s: fun(math.exp(s))
    s0, h = math.log(x0), 0.4
    f0, fm, fp = f(s0), f(s0 - h), f(s0 + h)
    for _ in range(60):
        if f0 <= fm and f0 <= fp:
            break
        if fm < fp:
            s0, fp, f0 = s0 - h, f0, fm
            fm = f(s0 - h)
        else:
            s0, fm, f0 = s0 + h, f0, fp
            fp = f(s0 + h)
        if s0 < math.log(x0) - 14:
            return f0, 0.0                      # no saturation: infimum at w* -> 0
    return minimise(fun, math.exp(s0 - h), math.exp(s0 + h), tol)


def predict(bands, beta, L, tol=1e-4):
    """(U, w*) for bounded bands or a single half line [(a, None)]."""
    if bands[0][1] is None:
        a = bands[0][0]
        U, ws = _bracketed(lambda w: U_halfline(a, beta, L, w), a + 4 * L / (math.pi * beta), 1e-7)
        return min(U, L), ws        # w* -> 0 gives U = L exactly
    guess = max(0.5 * min(min(abs(a), abs(b)) for a, b in bands), 2 * L / beta / max(1.0, math.log(2 + 2 * L / beta)))
    U, ws = _bracketed(lambda w: U_bounded(bands, beta, L, w), guess, tol)
    return min(U, L), ws


# ------------------------------------------------------------------ closed forms
def U_halfline_closed(a, beta, L):
    """S = {0} u [a, oo): (U, w*) in closed form; L_c = pi a beta / 2."""
    Lc = math.pi * a * beta / 2
    if L <= Lc:
        return L, 0.0
    l = L / Lc
    return 2 / math.pi * (L * math.asin(math.sqrt(1 / l)) + math.sqrt(Lc * (L - Lc))), 2 * a * math.sqrt(l * (l - 1))


def U_gapless(eta, beta, L, E0=0.0, ws=None):
    """S = R, target z* = E0 + i eta (domain: upper half-plane, lattice on the positive imaginary axis).
    p = z/sqrt(z^2+w*^2) opens the slit {i w, w >= w*}.  ws=None: use w* = 2L/beta."""
    ws = 2 * L / beta if ws is None else ws
    z = complex(E0, eta)

    def p(z):
        s = np.sqrt(z * z + ws * ws + 0j)
        return np.where(np.imag(z / s) >= 0, z / s, -z / s)
    p0 = complex(p(np.array(z)))
    H = 1 - (np.angle(p0 - 1) - np.angle(p0 + 1)) / math.pi
    x = (_GX + 1) / 2
    val = 0.0
    cuts = [0.0, eta / 4, eta, 2 * eta, ws] if 2 * eta < ws else [0.0, ws / 2, ws]
    for lo, hi in zip(cuts[:-1], cuts[1:]):
        y = x * x * (3 - 2 * x)
        y = y * y * (3 - 2 * y)
        jac = 6 * x * (1 - x) * 6 * (x * x * (3 - 2 * x)) * (1 - x * x * (3 - 2 * x))
        w = lo + (hi - lo) * y
        q = 1j * w / np.sqrt(ws * ws - w * w)
        val += np.sum(_GW / 2 * jac * np.log(np.abs((q - np.conj(p0)) / (q - p0)))) * (hi - lo)
    return L * H + beta / (2 * math.pi) * val


def U_gapless_closed(eta, beta, L):
    """E0 = 0: U = (2/pi)[L arcsin(Lc/L) + Lc arccosh(L/Lc)], Lc = beta eta/2 (U = L below Lc)."""
    Lc = beta * eta / 2
    return L if L <= Lc else 2 / math.pi * (L * math.asin(Lc / L) + Lc * math.acosh(L / Lc))


def U_even(band_t, t0, beta, L, ws, n=None):
    """Even spectra via t = z^2: S_bg = {z : z^2 in [t1,t2]} (t1 >= 0), target z0 with t0 = z0^2 <= 0
    (z0 = 0 for the residue, z0 = i eta for A_eta(0)).  Lattice pairs +-i w map to t = -w^2, so
    U = L H_t + (beta/2pi) int_0^{w*} g_t(t0; -w^2) dw  in the chart x = 1/(t - t0)."""
    t1, t2 = band_t
    if ws * ws <= -t0:
        return float(L)
    segs = [(complex(1 / (t2 - t0)), complex(1 / (t1 - t0))), (complex(-1 / (ws * ws + t0)), 0j)]
    if n is None:
        d = 1 / (t2 - t0)
        n = [int(min(400, 30 + 7 * math.sqrt(abs(q - p) / d) * 2)) for p, q in segs]
    T, W, A = _arcs(segs, n)
    N = len(T)
    M = np.zeros((N + 1, N + 1))
    M[:N, :N], M[:N, N], M[N, :N] = A, 1, W
    rhs = np.zeros((N + 1, 2))
    rhs[n[0]:N, 0] = 1
    rhs[N, 1] = 1
    s = np.linalg.solve(M, rhs)
    gam, V, f = s[N, 0], s[N, 1], s[:N, 1]
    g = lambda w: V + np.log(np.abs((1 / (-w * w - t0))[:, None] - T[None, :])) @ (W * f)
    x = (_GX + 1) / 2
    y = x * x * (3 - 2 * x)
    y2 = y * y * (3 - 2 * y)
    jac = 6 * x * (1 - x) * 6 * y * (1 - y)
    I, eta = 0.0, math.sqrt(-t0)
    for lo, hi in ([(0.0, eta), (eta, ws)] if eta > 0 else [(0.0, ws)]):
        I += np.sum(_GW / 2 * jac * g(lo + (hi - lo) * y2)) * (hi - lo)
    return L * gam + beta / (2 * math.pi) * I


def predict_even(band_t, t0, beta, L, tol=1e-5):
    eta = math.sqrt(-t0)
    s = math.sqrt(band_t[1])
    f = lambda w: U_even(band_t, t0, beta, L, w)
    guess = max(1.5 * eta, 0.1 * s, 2 * L / beta / max(1.0, math.log(2 + 2 * L / beta / s)))
    U, ws = _bracketed(f, guess, tol)
    return min(U, L), ws
