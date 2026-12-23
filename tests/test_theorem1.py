"""Every formula of docs/THEORY.md section 1, checked at >= 40 digits.  [NUM]: consistency checks, not proofs."""
import glob
import json
import pathlib

import mpmath as mp
import pytest

from herglotzor.gapless import RN, freq, lower, qN, upper

DPS = mp.mp.dps = 60
TOL = mp.mpf(10) ** -40
H, SQ = mp.mpf(1) / 2, 1 + mp.sqrt(2)          # evaluated at 60 digits
CASES = [(5, 1, 0, H), (5, 2, "0.3", H), (20, "0.25", 1, H), (3, "0.4", "-2.5", mp.mpf(1)), (7, "1.3", "0.8", mp.mpf("0.2"))]


def data(beta, eta, E0, kappa, N):
    zs = mp.mpc(E0, eta)
    w = [freq(beta, k, kappa) for k in range(N)]
    B = lambda z: mp.fprod((z - 1j * x) / (z + 1j * x) for x in w)
    dB = lambda k: mp.fprod((w[k] - w[j]) / (w[k] + w[j]) for j in range(N) if j != k) / (2j * w[k])
    return zs, mp.mpf(eta), w, B, dB


@pytest.mark.parametrize("beta,eta,E0,kappa", CASES)
@pytest.mark.parametrize("N", [0, 1, 4])
def test_lemma_1_2_rule(beta, eta, E0, kappa, N):
    zs, eta, w, B, dB = data(beta, eta, E0, kappa, N)
    q = abs(B(zs))
    al, lam = q / (2 * mp.pi * eta), B(zs) / q
    Q = lambda r: al * lam * (r - mp.conj(zs)) / (B(r) * (r - zs))
    gam = [-al * lam / dB(k) * (1j * w[k] - mp.conj(zs)) / (1j * w[k] - zs) for k in range(N)]
    c = mp.re(al * lam)
    for r in map(mp.mpf, ("-41", "-1.3", "0", "0.7", "9")):
        F = eta / mp.pi / ((r - zs.real) ** 2 + eta ** 2)
        res = F - c - mp.re(sum((g / (1j * x - r) for g, x in zip(gam, w)), mp.mpc(0)))
        assert abs(res + mp.re(Q(r))) < TOL and abs(abs(Q(r)) - al) < TOL
    assert abs(sum(abs(g) for g in gam) - al * RN(beta, eta, zs.real, N, kappa)) < TOL
    assert abs(q - qN(beta, eta, zs.real, N, kappa)) < TOL


@pytest.mark.parametrize("beta,eta,E0,kappa", CASES[1:])
@pytest.mark.parametrize("N", [1, 3])
def test_lemma_1_3_extremal_pair(beta, eta, E0, kappa, N):
    """Finite Blaschke product B_N: atoms are the real roots of Theta = +-1, weights from the pole of H_+-; nothing
    is taken from the closed form of G_rho, which is then compared."""
    zs, eta, w, B, _ = data(beta, eta, E0, kappa, N)
    q = abs(B(zs))
    lam = -q / B(zs)
    zer = [1j * x for x in w] + [zs]
    num = [mp.mpc(1)]                                    # prod (z - zero), increasing degree
    for a in zer:
        num = [(num[i - 1] if i else 0) - (a * num[i] if i < len(num) else 0) for i in range(len(num) + 1)]
    den = [mp.conj(c) for c in num]
    pair = {}
    for s in (1, -1):
        roots = mp.polyroots([lam * a - s * b for a, b in zip(num, den)][::-1], maxsteps=400, extraprec=400)
        assert len(roots) == N + 1 and all(abs(mp.im(r)) < TOL for r in roots)
        at = []
        for r in map(mp.re, roots):
            dpsi = sum(2 * mp.im(a) / abs(r - a) ** 2 for a in zer)      # derivative of arg Theta
            at.append((r, 2 * eta / (dpsi * abs(r - zs) ** 2)))          # harmonic-measure normalisation at z*
        assert abs(sum(m for _, m in at) - 1) < TOL and all(m > 0 for _, m in at)
        pair[s] = at
    G = lambda z: sum(m / (z - r) for r, m in pair[1]) - sum(m / (z - r) for r, m in pair[-1])
    for x in w:
        assert abs(G(1j * x)) < TOL
    for z in (mp.mpc("0.4", "0.9"), mp.mpc(-3, "0.1"), mp.mpc(0, 25)):
        Th = lam * B(z) * (z - zs) / (z - mp.conj(zs))
        assert abs(G(z) + 4j * eta * lam * B(z) / ((1 - Th ** 2) * (z - mp.conj(zs)) ** 2)) < TOL
        assert abs(G(z)) <= 4 * eta * abs(B(z)) / ((1 - abs(B(z)) ** 2) * abs(z - mp.conj(zs)) ** 2)
    assert abs(-mp.im(G(zs)) / mp.pi - q / (mp.pi * eta)) < TOL


@pytest.mark.parametrize("beta,eta,E0,kappa", CASES)
def test_lemma_1_4(beta, eta, E0, kappa):
    beta, eta, E0 = map(mp.mpf, (beta, eta, E0))
    x, N = beta * (eta - 1j * E0) / (2 * mp.pi), 25
    q = lambda N: abs(mp.gammaprod([N + kappa - x, kappa + x], [kappa - x, N + kappa + x]))
    assert abs(q(N) - qN(beta, eta, E0, N, kappa)) < TOL
    zs = mp.mpc(E0, eta)
    K = max(abs(1j * freq(beta, k, kappa) - mp.conj(zs)) / abs(1j * freq(beta, k, kappa) - zs) for k in range(400))
    for n in (1, 2, 3, 10, N):
        assert RN(beta, eta, E0, n, kappa) <= K * 2 * mp.pi / beta * n ** 2 * (n + 1) * SQ ** (2 * n - 1)


@pytest.mark.parametrize("beta,eta,E0", [(5, 1, 0), (5, 1, 1), (3, "0.2", 2)])
def test_theorem_1c_constants_in_the_far_regime(beta, eta, E0):
    """At eps = 10^-4000 the bounds with the N used in the proof sit inside a slightly enlarged asymptotic window."""
    beta, eta, E0 = map(mp.mpf, (beta, eta, E0))
    L = 4000 * mp.log(10)
    p, x = beta * eta / mp.pi, beta * (eta - 1j * E0) / (2 * mp.pi)
    C, q = abs(mp.gamma(H + x) / mp.gamma(H - x)), lambda N: abs(mp.gammaprod([N + H - x, H + x], [H - x, N + H + x]))
    N = int(mp.ceil(L / 2))
    w = freq(beta, N)
    lo = q(N) * mp.exp(-eta / w * mp.asinh(eta * mp.exp(L) / (E0 ** 2 + (w + eta) ** 2)))
    M = int(mp.floor(mp.mpf("0.98") * L / mp.log(3 + 2 * mp.sqrt(2))))
    up = q(M) * (1 + mp.exp(-L) * 10 * 2 * mp.pi / beta * mp.mpf(M) ** 2 * (M + 1) * SQ ** (2 * M - 1))
    assert C * (2 / mp.e) ** p * mp.mpf("0.99") < L ** p * lo < L ** p * up < C * mp.log(3 + 2 * mp.sqrt(2)) ** p * mp.mpf("1.06")


def test_theorem_1b_encloses_certified_values():
    files = glob.glob(str(pathlib.Path(__file__).resolve().parents[1] / "results/phase1/1b_smeared/*W100_*.json"))
    assert len(files) >= 30
    for f in files:
        r = json.load(open(f))
        a = [mp.mpf(r[k]) for k in ("beta", "eta", "E0")] + [mp.mpf(10) ** -r["eps_exponent"]]
        D = mp.mpf(r["certified_lower"]) * mp.pi * a[1]
        assert lower(*a, Nmax=20)[0] <= D <= upper(*a, Nmax=20)[0]
