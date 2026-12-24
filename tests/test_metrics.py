import pytest

from necessity_app.metrics import (
    compute_entropy_gradient,
    compute_kappa_r,
    compute_kappa_r_eff,
    compute_necessity_score,
    compute_tau,
    compute_tau_ai,
)
from necessity_app.models import ConstraintVector


def test_compute_tau_and_kappa_r():
    tau = compute_tau(mutual_information_sum=3.0, entropy=2.0)
    assert tau == pytest.approx(0.5)
    assert compute_kappa_r(tau=tau, tau_c=0.5) == pytest.approx(1.0)


def test_compute_tau_ai():
    assert compute_tau_ai(delta_h=2.0, e_syn=1.0, epsilon=1e-9) == pytest.approx(2.0, rel=1e-6)


def test_entropy_gradient_descending_is_positive():
    assert compute_entropy_gradient([1.2, 1.1, 1.0], dt=1.0) > 0


def test_kappa_r_eff_mean():
    assert compute_kappa_r_eff([1.0, 1.2, 0.8]) == pytest.approx(1.0)


def test_necessity_score_range():
    score = compute_necessity_score(
        ConstraintVector(
            recursion_rate=120.0,
            coherence_efficiency=0.9,
            persistence_time=1.1,
            contradiction_entropy=0.1,
            modal_tightness=0.85,
            resilience_ratio=1.2,
            syntactic_energy=1.0,
        )
    )
    assert 0.0 <= score <= 1.0
    assert score > 0.7
