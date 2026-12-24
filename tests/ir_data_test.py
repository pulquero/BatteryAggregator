from battery_service import IRData
import unittest


class IRDataTest(unittest.TestCase):
    def test_exactly_linear_samples(self):
        data = IRData(0.1, 0.0)
        for n in range(11):
            has_changed, _ = data.append_sample(5 + 0.01 * n, 0.1 * n)
        self.assertTrue(has_changed)
        self.assertAlmostEqual(data.ir, 0.1, places=6)
        self.assertAlmostEqual(data.err, 0.0, places=6)

    def test_noisy_samples(self):
        data = IRData(0.1, 0.0)
        samples = [(5.0, 0.0), (5.01, 0.1), (5.03, 0.3), (5.04, 0.38), (5.06, 0.61),
                   (5.07, 0.71), (5.09, 0.88), (5.10, 1.02), (5.12, 1.19), (5.14, 1.42), (5.15, 1.51)]
        for voltage, current in samples:
            data.append_sample(voltage, current)
        self.assertAlmostEqual(data.ir, 0.09884435092407085, places=12)
        self.assertAlmostEqual(data.err, 0.0010125694763553057, places=12)
