"""Analytic controls for a prospective ENT quantum test, 16 December 2026.

Run python quantum_check.py > rerun.json with NumPy and SciPy installed.
No QAOA parameter optimizer, remote service, credentials, input data or hardware required.
"""
import json
import math
import platform
from fractions import Fraction

import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import linprog


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def kron(a, b, c):
    return np.kron(np.kron(a, b), c)


def density(vec):
    return np.outer(vec, vec.conj())


def mean(op, rho):
    return float(np.trace(op @ rho).real)


def close(x, y, tol=1e-11):
    if not np.allclose(x, y, atol=tol, rtol=0):
        raise ArithmeticError(f"Failed comparison {x} and {y}")


Q = kron(Z, Z, I) + kron(I, Z, Z)
P = kron(X, X, X)
B = kron(X, I, I) + kron(I, X, I) + kron(I, I, X)
e = np.eye(8)
G = density((e[0] + e[7]) / math.sqrt(2))
U = np.ones(8) / math.sqrt(8)
Dx = (P - kron(X, Y, Y) - kron(Y, X, Y) - kron(Y, Y, X)) / 4
Dy = (kron(Y, X, X) + kron(X, Y, X) + kron(X, X, Y) - kron(Y, Y, Y)) / 4


def contrast(rho):
    return math.hypot(mean(Dx, rho), mean(Dy, rho))


def bounds(q, x):
    return max(0, (q + x - 1) / 2), min((q + 2) / 4, (1 + x) / 2)


def witness_checks():
    # Independent extremal calculation in the simultaneous eigenbasis.
    states = [(e[j] + sign * e[7 - j]) / math.sqrt(2)
              for j in range(4) for sign in (1, -1)]
    V = np.column_stack(states)
    close(V.conj().T @ V, np.eye(8))
    diags = []
    for A in (Q, P, G):
        D = V.conj().T @ A @ V
        close(D, np.diag(np.diag(D)))
        diags.append(np.diag(D).real)
    aq, ax, f = diags
    Aeq = np.vstack([np.ones(8), aq, ax])
    count, err = 0, 0.0
    for q in np.linspace(-2, 2, 17):
        for x in np.linspace(-1, 1, 9):
            for target, sign in zip(bounds(q, x), (1, -1)):
                opt = linprog(sign * f, A_eq=Aeq, b_eq=[1, q, x],
                              bounds=(0, None), method="highs")
                if not opt.success:
                    raise ValueError(opt.message)
                err = max(err, abs(sign * opt.fun - target))
                count += 1
    close(err, 0, 1e-9)
    # Verify that phase measurements isolate only the intended matrix elements.
    close(Dx, np.outer(e[0], e[7]) + np.outer(e[7], e[0]))
    close(Dy, 1j * (np.outer(e[7], e[0]) - np.outer(e[0], e[7])))
    phase_rho = density((e[0] + 1j * e[7]) / math.sqrt(2))
    close(mean(Dx, phase_rho), 0)
    close(mean(Dy, phase_rho), 1)
    return {"extremal_linear_programs": count, "max_absolute_error": err,
            "exact_observable_matrices_verified_numerically": True,
            "phase_control_quadratures": [mean(Dx, phase_rho), mean(Dy, phase_rho)]}


def circuit_checks():
    close(P @ B, B @ P)
    close(P @ Q, Q @ P)
    close(P @ U, U)
    close(np.linalg.eigvalsh(Q), [-2, -2, 0, 0, 0, 0, 2, 2])
    close(Q @ e[3], np.zeros(8))
    close(Q @ e[6], np.zeros(8))
    C1, C2 = (expm(-1j * g * Q) for g in [math.pi / 4, math.pi / 2])
    angles = np.linspace(0, math.pi / 8, 101).tolist()
    angles.append(math.asin(0.75) / 4)
    errors, rows = [], []
    for i, b in enumerate(angles):
        M = expm(-1j * b * B)
        psi = M.conj().T @ C2 @ M @ C1 @ U
        rho = density(psi)
        diag = np.diag(np.diag(rho))
        q, F = mean(Q, rho), mean(G, rho)
        errors.extend([abs(q - 2 * math.sin(4 * b)),
                       abs(F - ((1 + math.sin(4 * b)) / 2)**2),
                       abs(mean(P, rho) - 1), abs(contrast(rho) - F),
                       abs(mean(Q, diag) - q), abs(contrast(diag)),
                       abs(mean(G, diag) - F / 2)])
        if i in (0, 50, 100, 101):
            rows.append({"b_radians": b, "q": q, "x": mean(P, rho),
                         "F_GHZplus": F, "contrast": contrast(rho),
                         "dephased_q": mean(Q, diag), "dephased_F": mean(G, diag),
                         "dephased_contrast": contrast(diag)})
    close(max(errors), 0)
    return {"angles_checked": len(angles), "max_absolute_error": max(errors),
            "selected_angles": rows,
            "score_for_entire_reported_support": 0,
            "score_for_product_000": mean(Q, density(e[0]))}


def passive_checks():
    n = 1024
    p = 1e-6
    score = math.fsum(math.comb(n, k) * p**k * (1-p)**(n-k) * math.log(n/k)
                      for k in range(1, n+1))
    # Repeat without relying on very large combinatorial coefficients.
    prob = (1-p)**n
    terms = []
    for k in range(1, n+1):
        prob *= (n+1-k) * p / (k * (1-p))
        terms.append(prob * math.log(n/k))
    close(score, math.fsum(terms))
    # Reconstruct the first update separately from the population statistic.
    T1, T2, dt = 23000, 42000, 100
    rate = Fraction(1, T2) - Fraction(1, 2*T1)
    transverse = Fraction(1, 2*T1) + 2 * rate
    H = 5.2 * math.pi * Z
    rho = np.full((2, 2), 0.5, dtype=complex)
    d = -1j * (H @ rho - rho @ H)
    for L in [np.array([[0, 0], [1, 0]]) / math.sqrt(T1), math.sqrt(rate) * Z]:
        A = L.conj().T @ L
        d += L @ rho @ L.conj().T - 0.5 * (A @ rho + rho @ A)
    first = rho + dt * d
    first /= np.trace(first)
    eig = np.linalg.eigvalsh(first)
    close(eig.sum(), 1)
    if not eig[0] < 0:
        raise ArithmeticError("Positivity failure expected")
    close(1/float(transverse), 38640)
    # Exact reference for the displayed orientation L1 = |1><0| / sqrt(T1).
    a = math.exp(-dt/T1)/2
    c = np.exp((-float(transverse) - 1j * 5.2 * 2 * math.pi) * dt)/2
    exact = np.array([[a, c], [c.conjugate(), 1-a]])
    if np.linalg.eigvalsh(exact)[0] < 0:
        raise ArithmeticError("Reference state failed positivity")
    return {"ideal_excited_state_population_decay_kappa_1p15_time_in_T1": 1.15 * math.log(2),
            "finite_shot_example": {"shots": n, "probability": p, "zero_count_probability": (1-p)**n,
                                    "expected_implemented_statistic": score,
                                    "ideal_positive_domain_statistic": -math.log(p)},
            "displayed_euler_eigenvalues": eig.tolist(),
            "exact_evolution_eigenvalues_same_printed_generator": np.linalg.eigvalsh(exact).tolist(),
            "printed_transverse_time_ns": int(1/transverse)}


if __name__ == "__main__":
    result = {"date": "2026-12-16", "new_observations": 0,
              "historical_optimizer_recovered": False,
              "scope": "Ideal mathematical controls and diagnostic reconstructions only",
              "versions": {"python": platform.python_version(), "numpy": np.__version__,
                           "scipy": scipy.__version__},
              "witness": witness_checks(), "circuit": circuit_checks(),
              "single_qubit": passive_checks()}
    print(json.dumps(result, indent=2, allow_nan=False))
