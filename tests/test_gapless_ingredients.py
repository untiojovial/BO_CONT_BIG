"""Ingredients of the explicit gapless bounds (candidate theorem T1), checked at 40 digits.  [NUM], not a proof."""
import mpmath as mp
import pytest

DPS = mp.mp.dps = 40
CASES = [(5, 1, 0), (5, 2, 0), (20, "0.25", 0), (5, 1, 1), (3, "0.4", "-2.5")]


def setup(beta, eta, E0, N):
    beta, zs = mp.mpf(beta), mp.mpc(E0, eta)
    w = [(2 * k + 1) * mp.pi / beta for k in range(N)]
    B = lambda z: mp.fprod((z - 1j * x) / (z + 1j * x) for x in w)
    dB = lambda k: mp.fprod((1j * w[k] - 1j * w[j]) / (1j * w[k] + 1j * w[j]) for j in range(N) if j != k) / (2j * w[k])
    return beta, zs, w, B, dB


@pytest.mark.parametrize("beta,eta,E0", CASES)
def test_rule_is_a_partial_fraction(beta, eta, E0):
    """B(z*)/(B(r)(z*-r)) = 1/(z*-r) - sum_k g_k/(i w_k - r),  g_k = B(z*)/(B'(i w_k)(i w_k - z*)) up to the sign fixed here."""
    beta, zs, w, B, dB = setup(beta, eta, E0, 7)
    for r in map(mp.mpf, ("-30", "-1.7", "0", "0.3", "12")):
        lhs = B(zs) / (B(r) * (zs - r))
        rhs = 1 / (zs - r) - sum(B(zs) / (dB(k) * (zs - 1j * w[k])) / (1j * w[k] - r) for k in range(7))
        assert abs(lhs - rhs) < mp.mpf(10) ** -33
        assert abs(abs(B(r)) - 1) < mp.mpf(10) ** -36


@pytest.mark.parametrize("beta,eta,E0", CASES)
def test_gamma_asymptotics(beta, eta, E0):
    """|B_N(z*)| = |Gamma(N+1/2-x)Gamma(1/2+x) / (Gamma(1/2-x)Gamma(N+1/2+x))| ~ |Gamma(1/2+x)/Gamma(1/2-x)| N^(-beta eta/pi)."""
    beta, zs, w, B, _ = setup(beta, eta, E0, 40)
    x, N, h = beta * (zs.imag - 1j * zs.real) / (2 * mp.pi), 40, mp.mpf(1) / 2
    q = lambda N: abs(mp.gammaprod([N + h - x, h + x], [h - x, N + h + x]))
    assert abs(abs(B(zs)) / q(N) - 1) < mp.mpf(10) ** -33
    big = mp.mpf(10) ** 8
    assert abs(q(big) * big ** (beta * zs.imag / mp.pi) / abs(mp.gamma(h + x) / mp.gamma(h - x)) - 1) < 1e-6


def test_derivative_growth_is_at_most_exponential():
    """max_k 1/(w_k |B_N'(i w_k)|) grows with rate log(3+2 sqrt 2) per node: kappa < 1/log(3+2 sqrt 2) = 0.567 suffices."""
    rate = mp.log(3 + 2 * mp.sqrt(2))
    v = {}
    for N in (40, 80):
        _, _, w, _, dB = setup(5, 1, 0, N)
        v[N] = max(mp.log(1 / (w[k] * abs(dB(k)))) for k in range(N))
        assert v[N] < rate * N
    assert abs((v[80] - v[40]) / 40 - rate) < 0.05
