"""Theorem 1 (gapless regime, S = R): closed two-sided bounds, 50-digit mpmath.  D = pi eta Delta_eps, z* = E0 + i eta,
w_k = (2 pi/beta)(k + kappa), kappa = 1/2 fermionic, 1 bosonic without the zero frequency."""
import mpmath as mp


def freq(beta, k, kappa=mp.mpf(1) / 2):
    return 2 * mp.pi / mp.mpf(beta) * (k + kappa)


def qN(beta, eta, E0, N, kappa=mp.mpf(1) / 2):
    z = mp.mpc(E0, eta)
    return mp.fprod(abs((z - 1j * freq(beta, k, kappa)) / (z + 1j * freq(beta, k, kappa))) for k in range(N))


def RN(beta, eta, E0, N, kappa=mp.mpf(1) / 2):
    """Noise factor: sum_k |i w_k - conj z*| / (|i w_k - z*| |B_N'(i w_k)|)."""
    z, tot = mp.mpc(E0, eta), mp.mpf(0)
    for k in range(N):
        w = freq(beta, k, kappa)
        inv = 2 * w * mp.fprod((k + j + 2 * kappa) / abs(k - j) for j in range(N) if j != k)
        tot += inv * abs(1j * w - mp.conj(z)) / abs(1j * w - z)
    return tot


def upper(beta, eta, E0, eps, Nmax=60, kappa=mp.mpf(1) / 2):
    """min_N q_N (1 + eps R_N), valid for every closed S in R."""
    best = (mp.mpf(1), 0)
    for N in range(1, Nmax):
        v = qN(beta, eta, E0, N, kappa) * (1 + eps * RN(beta, eta, E0, N, kappa))
        best = min(best, (v, N))
    return best


def lower(beta, eta, E0, eps, Nmax=60, kappa=mp.mpf(1) / 2):
    """max_N q_N exp(-tau eta), sinh(tau w_N) = eta / (eps (E0^2 + (w_N + eta)^2)); S = R."""
    best = (mp.mpf(0), 0)
    for N in range(Nmax):
        w = freq(beta, N, kappa)
        tau = mp.asinh(eta / (eps * (E0 ** 2 + (w + eta) ** 2))) / w
        best = max(best, (qN(beta, eta, E0, N, kappa) * mp.exp(-tau * eta), N))
    return best
