"""Offline software checks with constructed counts. No provider or hardware."""
import ast
from hashlib import sha256
import math
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import Mock

import numpy as np
import pytest

from Simulationa import Quantum_validation as example
from Simulationa.quantum_history import ARCHIVE, SOURCE, historical_bytes

ROOT = Path(__file__).resolve().parents[1]


def test_preserved_failure_and_calculation():
    old = historical_bytes(ROOT, SOURCE)
    assert sha256(old).hexdigest() == '7e16a18ce74f2b3c34778b6e6d0f34738107092eb653895c789fb00feb26ae3e'
    with pytest.raises(SyntaxError) as error:
        ast.parse(old)
    assert error.value.lineno == 58
    # Separately identify the one-character control and the operational repair.
    control = old.replace(b'> 1.15],', b'> 1.15)],')
    assert sha256(control).hexdigest() == 'dc97b56b15e1fb3f37c6ee523c70fd1b1531760a9a7e979a4b287b0f66399bb8'
    ast.parse(control)
    live = (ROOT / SOURCE).read_bytes()
    body = old[old.index(b'    # Connect to IBM'):old.index(b"        'critical_time':")]
    assert body in live
    assert b"'nabla_N': np.gradient(kappa_R_values, time_points).mean()" in live
    # The control alone returns index zero even when the mask is empty of hits.
    assert np.argmax(np.array([0., 1.15]) > 1.15) == 0
    with pytest.raises(IndexError):
        np.array([0., 1.])[0][0]


@pytest.mark.parametrize('target', [ARCHIVE, SOURCE])
def test_source_mutations_fail_closed(tmp_path, target):
    for name in (SOURCE, ARCHIVE):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((ROOT / name).read_bytes())
    assert historical_bytes(tmp_path, SOURCE) == (ROOT / ARCHIVE).read_bytes()
    file = tmp_path / target
    file.write_bytes(file.read_bytes().replace(b'1.15', b'1.16', 1))
    with pytest.raises(ValueError, match='Changed source'):
        historical_bytes(tmp_path, SOURCE)
    file.unlink()
    with pytest.raises(FileNotFoundError):
        historical_bytes(tmp_path, SOURCE)


def test_strict_boundary_and_first_sample():
    below = np.nextafter(1.15, -np.inf)
    above = np.nextafter(1.15, np.inf)
    assert example.first_observed_time([0, 1], [below, 1.15]) is None
    assert example.first_observed_time([0, 1], [above, 2]) == 0.0
    assert example.first_observed_time([0, 1, 4, 7], [below, 1.15, above, 3]) == 4.0


@pytest.mark.parametrize('times, scores', [
    ([], []), ([0], [1, 2]), ([0], [math.nan]), ([math.inf], [1]), ([[0]], [[2]]),
    ([0, 0], [0, 2]), ([4, 2], [2, 1]), ([0], [2j]), (['0'], [2]),
    ([0], np.ma.array([1.3], mask=[True])), (np.ma.array([0], mask=[True]), [1.3])
])
def test_invalid_observations_are_not_no_detection(times, scores):
    with pytest.raises(ValueError):
        example.first_observed_time(times, scores)


@pytest.fixture
def replay(monkeypatch):
    # Only the I/O boundary is simulated. Execute the real scoring and return block.
    service, simulator, plot = Mock(), Mock(), Mock()
    properties = service.return_value.backend.return_value.properties.return_value
    properties.t1.return_value = 20e-9
    properties.t2.return_value = 10e-9
    for name, module in {
        'matplotlib': SimpleNamespace(pyplot=plot),
        'matplotlib.pyplot': plot,
        'qiskit': SimpleNamespace(QuantumCircuit=Mock(), transpile=Mock()),
        'qiskit_aer': SimpleNamespace(AerSimulator=simulator),
        'qiskit_ibm_runtime': SimpleNamespace(QiskitRuntimeService=service)
    }.items():
        monkeypatch.setitem(sys.modules, name, module)

    def run(counts):
        assert len(counts) == 50
        backend = simulator.from_backend.return_value
        backend.run.return_value.result.return_value.get_counts.side_effect = [
            {'0': 1024 - m, '1': m} if m else {'0': 1024} for m in counts
        ]
        result = example.simulate_qubit_decoherence(0)
        times, scores = plot.plot.call_args.args[:2]
        assert result['observed_window_ns'] == (0.0, 30.0)
        assert result['t1'] == 20 and result['t2'] == 10
        np.testing.assert_array_equal(times, np.linspace(0, 30, 50))
        return result, np.array(scores)
    return run


def test_all_counts_against_independent_arithmetic(replay):
    # Padding repeats the last endpoint only to fill the 50-sample time grid.
    counts = list(range(1025)) + [1024] * 25
    observed = []
    for start in range(0, len(counts), 50):
        result, scores = replay(counts[start:start+50])
        observed.extend(scores)
        # One-sided differences at endpoints, central differences inside.
        dt = 30 / 49
        slopes = [(scores[1] - scores[0]) / dt, (scores[-1] - scores[-2]) / dt]
        slopes.extend((scores[i+1] - scores[i-1]) / (2 * dt) for i in range(1, 49))
        assert result['nabla_N'] == pytest.approx(math.fsum(slopes) / 50, rel=1e-12, abs=1e-14)
    expected = [math.log2(1024 / m) if m else 0 for m in counts]
    np.testing.assert_allclose(observed, expected, rtol=1e-14, atol=1e-15)
    # -log2(m / 1024) > 23/20 has an integer test for positive m.
    exact = [m for m in range(1, 1025) if m**20 * 2**23 < 1024**20]
    assert [m for m, score in enumerate(observed[:1025]) if score > 1.15] == exact
    assert exact == list(range(1, 462))
    assert [observed[i] for i in (0, 256, 512, 1024)] == [0, 2, 1, 0]


def test_no_detection_and_scalar_output(replay):
    missed, _ = replay([512] * 50)
    assert missed['critical_time'] is None
    assert '[0.0, 30.0] ns' in example.describe_detection(missed)
    initial, _ = replay([461] * 50)
    assert initial['critical_time'] == 0.0
    assert 't = 0.0 ns' in example.describe_detection(initial)
    late, _ = replay([462] * 49 + [461])
    assert late['critical_time'] == 30.0
    assert 't = 30.0 ns' in example.describe_detection(late)
