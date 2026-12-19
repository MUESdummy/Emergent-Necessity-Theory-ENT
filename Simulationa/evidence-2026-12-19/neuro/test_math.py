"""Unit tests on constructed inputs. No experimental conclusions from fixtures."""
import math
import unittest
import numpy as np
from pilot import tau, pe, compare, complexity
from verify import second_entropy

class MathChecks(unittest.TestCase):
    def test_endpoints(self):
        for d in [2, 9, 23]:
            self.assertEqual(tau(np.eye(d)), 0.0)
            self.assertAlmostEqual(tau(np.ones((d, d))), -d * math.log(d))

    def test_two_leads(self):
        for r in np.linspace(-1, 1, 257):
            observed = tau(np.array([[1, r], [r, 1]]))
            self.assertAlmostEqual(observed, -(1 + abs(r)) * math.log1p(abs(r)))
            self.assertLessEqual(observed, 0)

    def test_reject_input(self):
        for m in [np.zeros((2, 2)), np.array([[1, np.nan], [np.nan, 1]])]:
            with self.assertRaises(ValueError):
                tau(m)

    def test_ordinal_ties(self):
        self.assertEqual(pe(np.ones(8)), 0)
        self.assertEqual(pe(np.arange(8)), 0)
        x = np.random.default_rng(19).integers(-4, 5, size=(500, 3)).astype(float)
        np.testing.assert_allclose(complexity(x, 100), second_entropy(x, 100),
                                   rtol=0, atol=1e-12)

    def test_continuous_vs_threshold(self):
        scores = np.repeat(np.array([[0.], [-1.], [-1.], [-2.]]), 4, axis=1)
        stats = compare(np.array([True, True, False, False]), scores)
        self.assertEqual(stats['balanced_accuracy'], .5)
        self.assertEqual(stats['rank_AUC']['tau'], .875)

if __name__ == "__main__":
    unittest.main()
