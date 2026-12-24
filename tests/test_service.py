from necessity_app.models import ConstraintVector
from necessity_app.service import NecessityRigourEngine


def test_engine_evaluate_returns_structured_result():
    engine = NecessityRigourEngine()
    result = engine.evaluate(
        domain="qaoa",
        mutual_information_sum=3.0,
        entropy=2.0,
        coherence_series=[1.2, 1.1, 1.0],
        constraints=ConstraintVector(
            recursion_rate=130.0,
            coherence_efficiency=0.95,
            persistence_time=1.2,
            contradiction_entropy=0.05,
            modal_tightness=0.9,
            resilience_ratio=1.25,
            syntactic_energy=1.0,
        ),
    )

    assert result.domain == "qaoa"
    assert result.tau > 0
    assert result.kappa_r > 0
    assert result.provenance["threshold_source"] == "README.md"
