from __future__ import annotations

import math
from typing import Iterable, Sequence

from .models import ConstraintVector


def compute_tau(mutual_information_sum: float, entropy: float) -> float:
    if entropy <= 0:
        raise ValueError("entropy must be > 0")
    return (mutual_information_sum - entropy) / entropy


# Reading note, 2026-12-24 (comment only, no behaviour change).
# epsilon keeps the division defined. The study files use 1e-8 in the wording
# study and the older Qwen pilot and 1e-9 in the S-R1 pilot and the forecasts.
# With a positive e_syn neither value can change the sign of the result.
# See https://emergent-necessity.org/glossary.html#note-epsilon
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


# Reading note, 2026-12-24 (comment only, no behaviour change).
# This example score is NOT the ENT-Bench v0.4 composite and produced none of
# the published ENT-Bench results. Three seven-measure scores exist:
#   1. ENT-Bench v0.4 composite: sqrt(min * geometric mean) of seven axes,
#      positive at or above 0.29867 (papers/ent-bench-v04).
#   2. This function: the plain average of seven differently defined inputs.
#      service.py compares it with 0.5.
#   3. An archived helper script: 0.55 * min + 0.45 * geometric mean.
# For context, in ENT-Bench v0.4 the plain average of the seven axes accepted
# 30 of 224 deliberately misleading examples, against one for the composite.
# The seventh term below rises with syntactic energy. The ENT-Bench seventh
# axis is an efficiency, so the two point in different directions.
# The divisor 1.15 is the lower edge of the historical kappa_R band, whose
# universal calibration is unverified.
# See https://emergent-necessity.org/glossary.html#note-three-scores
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
