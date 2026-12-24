from __future__ import annotations

import math
from typing import Iterable, Sequence

from .models import ConstraintVector


def compute_tau(mutual_information_sum: float, entropy: float) -> float:
    if entropy <= 0:
        raise ValueError("entropy must be > 0")
    return (mutual_information_sum - entropy) / entropy


def compute_tau_ai(delta_h: float, e_syn: float, epsilon: float = 1e-9) -> float:
    if epsilon <= 0:
        raise ValueError("epsilon must be > 0")
    return delta_h / (e_syn + epsilon)


def compute_kappa_r(tau: float, tau_c: float) -> float:
    if tau_c <= 0:
        raise ValueError("tau_c must be > 0")
    return tau / tau_c


def compute_kappa_r_eff(samples: Sequence[float]) -> float:
    if not samples:
        raise ValueError("samples cannot be empty")
    return sum(samples) / len(samples)


def compute_entropy_gradient(signal: Sequence[float], dt: float = 1.0) -> float:
    if dt <= 0:
        raise ValueError("dt must be > 0")
    if len(signal) < 2:
        return 0.0
    gradients = [(signal[i + 1] - signal[i]) / dt for i in range(len(signal) - 1)]
    return -sum(gradients) / len(gradients)


def compute_necessity_score(
    constraints: ConstraintVector,
    recursion_baseline: float = 100.0,
    persistence_baseline: float = 1.0,
    syntactic_energy_baseline: float = 1.0,
) -> float:
    if recursion_baseline <= 0 or persistence_baseline <= 0 or syntactic_energy_baseline <= 0:
        raise ValueError("baselines must be > 0")

    recursion = min(1.0, constraints.recursion_rate / recursion_baseline)
    coherence = min(1.0, max(0.0, constraints.coherence_efficiency))
    persistence = min(1.0, constraints.persistence_time / persistence_baseline)
    contradiction = 1.0 / (1.0 + max(0.0, constraints.contradiction_entropy))
    modal = min(1.0, max(0.0, constraints.modal_tightness))
    resilience = min(1.0, max(0.0, constraints.resilience_ratio / 1.15))
    syntactic = min(1.0, constraints.syntactic_energy / syntactic_energy_baseline)

    values = [recursion, coherence, persistence, contradiction, modal, resilience, syntactic]
    return sum(values) / len(values)
