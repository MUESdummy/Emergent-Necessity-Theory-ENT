from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from .models import DomainThreshold


_REPO_ROOT = Path(__file__).resolve().parents[1]

# Reading note, 2026-12-24 (comment only, no value changed).
# These four pairs are copied from the historical list in README.md.
# - tau_p here is the same domain threshold that README.md writes as tau_c in
#   its formal definitions. service.py uses it as the default tau_c.
# - The README also records a historical band 1.15 <= kappa_R <= 1.32. Two of
#   the kappa_r values below (1.02 and 1.01) are under its lower edge. Both
#   statements are preserved. The band is unverified and the kappa definitions
#   differ between domains.
# - "qaoa" is a quantum anchor. Quantum results are under the integrity pause
#   of 2026-12-16 and are not eligible as evidence.
# - "string_vacua_stability" is the anchor the home page calls cosmological.
# - All four are historical proposed anchors with different instruments behind
#   them. None is an established constant.
# See https://emergent-necessity.org/glossary.html#reading-notes
_DOMAIN_THRESHOLDS: Dict[str, DomainThreshold] = {
    "qaoa": DomainThreshold("qaoa", tau_p=1.5, kappa_r=1.32, source="README.md"),
    "eeg_recovery": DomainThreshold("eeg_recovery", tau_p=0.5, kappa_r=1.18, source="README.md"),
    "llm_symbolic_drift": DomainThreshold("llm_symbolic_drift", tau_p=0.6, kappa_r=1.02, source="README.md"),
    "string_vacua_stability": DomainThreshold(
        "string_vacua_stability", tau_p=1.8, kappa_r=1.01, source="README.md"
    ),
}


def get_domain_threshold(domain: str) -> DomainThreshold:
    key = domain.strip().lower()
    if key not in _DOMAIN_THRESHOLDS:
        raise KeyError(f"Unknown ENT domain: {domain}")
    return _DOMAIN_THRESHOLDS[key]


def list_domain_thresholds() -> Dict[str, DomainThreshold]:
    return dict(_DOMAIN_THRESHOLDS)


def build_internal_catalog() -> Dict[str, List[str]]:
    """Curated ENT assets available internally to the Necessity App."""
    assets = {
        "simulation_methods": [
            _REPO_ROOT / "Simulationa" / "Quantum_validation.py",
            _REPO_ROOT / "Simulationa" / "Neural_validation.py",
            _REPO_ROOT / "Simulationa" / "protein_validation.py",
            _REPO_ROOT / "Simulationa" / "iit_correlation.py",
            _REPO_ROOT / "Unifying ENT_ev.py",
            _REPO_ROOT / "ENT_Py.Code for Complete Simulations.py",
        ],
        "formal_models": [
            _REPO_ROOT / "ENT_Emergent_Dimensionality_and_Necessity_Audit.md",
            _REPO_ROOT / "7-Constraints",
            _REPO_ROOT / "Consciousness_Structure_Calibration" / "Core-Metrics",
        ],
        "ontology": [_REPO_ROOT / "ontology" / "ent_core.owl"],
    }
    return {
        key: [str(path.resolve()) for path in paths if path.exists()]
        for key, paths in assets.items()
    }
