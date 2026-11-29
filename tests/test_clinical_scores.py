"""Healthcare impact of the PyOD #792 and Evidently #1998 fixes."""

import math
import unittest
import warnings

import numpy as np

from streamsim.src.detectors.hr_anomaly import (
    HeartRateAnomalyDetector,
    unify_outlier_probability,
)


def _score_after_flat_warmup(detector, beats, next_value, column="heart_rate"):
    """Warmup collects beats, the next call freezes the baseline, then we score."""
    for _ in range(beats):
        detector.update(72.0, column=column)
    detector.update(72.0, column=column)
    return detector.update(next_value, column=column)


class ClinicalScoreTests(unittest.TestCase):
    def test_flat_heart_rate_probability_is_finite(self):
        # Stuck ECG lead: every beat is 72 BPM, so the training std is 0.
        # The unfixed unify division is NaN. The fix returns 0.
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            raw = (np.asarray(72.0) - 72.0) / (np.asarray(0.0) * np.sqrt(2.0))
        self.assertTrue(np.isnan(raw))
        self.assertEqual(unify_outlier_probability(72.0, 72.0, 0.0), 0.0)

        detector = HeartRateAnomalyDetector(warmup_beats=5, confirmation_count=1)
        alert = _score_after_flat_warmup(detector, 5, 72.0)
        self.assertFalse(alert)
        self.assertEqual(detector.unify_probability, 0.0)

    def test_flat_baseline_marks_a_higher_rate_certain(self):
        self.assertEqual(unify_outlier_probability(140.0, 72.0, 0.0), 1.0)
        detector = HeartRateAnomalyDetector(warmup_beats=5, confirmation_count=1)
        alert = _score_after_flat_warmup(detector, 5, 140.0)
        self.assertTrue(alert)
        self.assertEqual(detector.unify_probability, 1.0)

    def test_missing_heart_rate_stays_missing(self):
        self.assertTrue(math.isnan(unify_outlier_probability(float("nan"), 72.0, 0.0)))
        detector = HeartRateAnomalyDetector(warmup_beats=3, confirmation_count=1)
        _score_after_flat_warmup(detector, 3, float("nan"))
        self.assertTrue(math.isnan(detector.unify_probability))

    def test_vital_is_not_its_timestamp_column(self):
        # Unfixed: "heart_rate" in "heart_rate_timestamp" is True, so the
        # vital would be dropped and never scored.
        self.assertIn("heart_rate", "heart_rate_timestamp")
        detector = HeartRateAnomalyDetector(
            warmup_beats=3,
            confirmation_count=1,
            datetime_features="heart_rate_timestamp",
        )
        alert = _score_after_flat_warmup(detector, 3, 140.0, column="heart_rate")
        self.assertTrue(alert)
        self.assertEqual(detector.unify_probability, 1.0)

        # The timestamp itself is not a vital, and it must not rescore.
        self.assertFalse(detector.update(40.0, column="heart_rate_timestamp"))
        self.assertEqual(detector.unify_probability, 1.0)

    def test_prediction_column_is_not_its_timestamp(self):
        # Evidently #1998 on the forecast fields this stream already uses.
        self.assertIn("prediction", "prediction_timestamp_utc")
        detector = HeartRateAnomalyDetector(
            warmup_beats=3,
            confirmation_count=1,
            datetime_features="prediction_timestamp_utc",
        )
        scored = _score_after_flat_warmup(detector, 3, 72.0, column="prediction")
        self.assertFalse(scored)
        self.assertEqual(detector.unify_probability, 0.0)
        self.assertFalse(detector.update(140.0, column="prediction_timestamp_utc"))
        self.assertEqual(detector.unify_probability, 0.0)

    def test_varying_heart_rate_matches_erf(self):
        mu, sigma = 70.0, 5.0
        expected = min(1.0, max(0.0, math.erf((90.0 - mu) / (sigma * math.sqrt(2.0)))))
        self.assertAlmostEqual(unify_outlier_probability(90.0, mu, sigma), expected)


if __name__ == "__main__":
    unittest.main()
