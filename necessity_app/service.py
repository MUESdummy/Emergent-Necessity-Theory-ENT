from __future__ import annotations

from typing import Dict, Optional, Sequence

from .data import build_internal_catalog, get_domain_threshold
from .metrics import (
    compute_entropy_gradient,
    compute_kappa_r,
    compute_kappa_r_eff,
    compute_necessity_score,
    compute_tau,
)
from .models import ConstraintVector, NecessityEvaluation


class NecessityRigourEngine:
    """Internal ENT adapter for Necessity App rigor checks."""

    def catalog(self) -> Dict[str, Sequence[str]]:
        return build_internal_catalog()

    def evaluate(
        self,
        domain: str,
        mutual_information_sum: float,
        entropy: float,
        constraints: ConstraintVector,
        coherence_series: Optional[Sequence[float]] = None,
        tau_c: Optional[float] = None,
        synthetic: bool = False,
    ) -> NecessityEvaluation:
        threshold = get_domain_threshold(domain)
        tau = compute_tau(mutual_information_sum=mutual_information_sum, entropy=entropy)
        effective_tau_c = tau_c if tau_c is not None else threshold.tau_p
        kappa_r = compute_kappa_r(tau=tau, tau_c=effective_tau_c)

        kappa_samples = list(coherence_series) if coherence_series else [kappa_r]
        kappa_r_eff = compute_kappa_r_eff(kappa_samples)
        entropy_gradient = compute_entropy_gradient(kappa_samples)
        necessity_score = compute_necessity_score(constraints)

        # Reading note, 2026-12-24 (comment only, no behaviour change).
        # "structurally_stable" is this example's label for "at or above both
        # cutoffs". Per the 2026-12-13 correction, calling a system stable
        # needs independent outcome evidence. The 0.5 here is this example's
        # own cutoff for a plain average. It is unrelated to the ENT-Bench
        # cutoff 0.29867 and to the +0.5 raw neural threshold. The "qaoa"
        # domain uses a quantum anchor that is under the integrity pause.
        # See https://emergent-necessity.org/glossary.html#note-three-scores
        structurally_stable = kappa_r_eff >= 1.0 and necessity_score >= 0.5

        return NecessityEvaluation(
            domain=threshold.domain,
            tau=tau,
            tau_c=effective_tau_c,
            kappa_r=kappa_r,
            kappa_r_eff=kappa_r_eff,
            entropy_gradient=entropy_gradient,
            necessity_score=necessity_score,
            structurally_stable=structurally_stable,
            provenance={
                "threshold_source": threshold.source,
                "data_source": "synthetic" if synthetic else "internal",
            },
        )
