from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict


@dataclass(frozen=True)
class DomainThreshold:
    domain: str
    tau_p: float
    kappa_r: float
    source: str


@dataclass(frozen=True)
class ConstraintVector:
    recursion_rate: float
    coherence_efficiency: float
    persistence_time: float
    contradiction_entropy: float
    modal_tightness: float
    resilience_ratio: float
    syntactic_energy: float


@dataclass(frozen=True)
class NecessityEvaluation:
    domain: str
    tau: float
    tau_c: float
    kappa_r: float
    kappa_r_eff: float
    entropy_gradient: float
    necessity_score: float
    structurally_stable: bool
    provenance: Dict[str, str] = field(default_factory=dict)
