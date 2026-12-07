import unittest
import numpy as np
from core.processing import extract_features, motion_score
from core.simulator import generate_signal

class ProcessingTests(unittest.TestCase):
    def test_simulator_shape(self):
        t, x = generate_signal(duration_s=5, sample_rate_hz=10, subcarriers=8, seed=1)
        self.assertEqual(x.shape, (50, 8))
        self.assertEqual(len(t), 50)

    def test_static_lower_variation_than_motion(self):
        _, static = generate_signal(duration_s=20, motion=False, noise_level=0.005, seed=10)
        _, moving = generate_signal(duration_s=20, motion=True, noise_level=0.005, seed=10)
        fs = extract_features(static)
        fm = extract_features(moving)
        self.assertGreater(fm["variation_rms"], fs["variation_rms"])

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            extract_features(np.ones((1, 4)))

    def test_score_label(self):
        features = {"variation_rms": 0.1}
        result = motion_score(features, threshold=0.05)
        self.assertEqual(result["label"], "Motion-like variation")

if __name__ == "__main__":
    unittest.main()
