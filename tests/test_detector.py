"""Offline regression tests for binning, fit diagnostics and missing exposures."""
import unittest
from unittest.mock import patch

import numpy as np
from astropy.table import Table
from scipy.optimize import least_squares

from exoplanet_research import detector


class BinningTests(unittest.TestCase):
    def test_edges_missing_and_min_count(self):
        time = np.array([-1., 0., 0.1, 1., 1.1, 3., 4., 5.])
        flux = np.array([111., 1., 3., 7., np.nan, 20., 22., 222.])
        edges = np.arange(5)
        np.testing.assert_allclose(
            detector._binned_medians(time, flux, edges, include_last=True),
            [2., 7., np.nan, 21.],
        )
        np.testing.assert_allclose(
            detector._binned_medians(time, flux, edges, min_points=2),
            [2., np.nan, np.nan, np.nan],
        )

    def test_matches_per_bin_reference(self):
        rng = np.random.default_rng(11)
        time = np.sort(rng.uniform(0, 1, 2000))
        flux = rng.normal(size=time.size)
        edges = np.linspace(0, 1, 301)
        expected = []
        for left, right in zip(edges[:-1], edges[1:]):
            group = flux[(time >= left) & (time < right)]
            expected.append(np.median(group) if len(group) >= 5 else np.nan)
        np.testing.assert_allclose(
            detector._binned_medians(time, flux, edges, min_points=5), expected,
            rtol=0, atol=0,
        )


class DetectionTests(unittest.TestCase):
    def detect(self, gap=None):
        # A four-hour transit in ten days of two-minute photometry.
        index = np.arange(-3600, 3601)
        hours = index / 30
        time = 1800 + hours / 24
        flux = detector.trapezoid_model(time, 1800., .009, 4 / 24, .6, 1.)
        flux += np.random.default_rng(81).normal(0, .0004, len(time))
        quality = np.zeros(len(time), dtype=int)
        if gap is not None:
            # Retain one sample per 10-min search bin so the box can still pass.
            quality[gap(hours) & (index % 5 != 0)] = 4096
        lc = Table({"pdcsap_flux": flux, "quality": quality})
        lc.time = time
        candidates, diag = detector.detect_single_transits(lc, tic_id=123, sector=9)
        self.assertEqual(diag["status"], "OK")
        self.assertEqual(len(candidates), 1)
        return candidates[0]

    def test_clean_transit(self):
        c = self.detect()
        self.assertEqual(c.tier, "PASS_A")
        self.assertAlmostEqual(c.t0_btjd, 1800., delta=2 / 1440)
        self.assertAlmostEqual(c.depth_ppm, 9000., delta=300.)
        for key in ("core_coverage", "left_coverage", "right_coverage"):
            self.assertGreater(c.to_dict()[key], .95)

    def test_sparse_core_kept_for_review(self):
        c = self.detect(lambda h: abs(h) < .67)
        self.assertLess(c.core_coverage, .5)
        self.assertIn("SPARSE_CORE", c.flags)
        self.assertEqual(c.tier, "PASS_B")

    def test_baselines_checked_separately(self):
        for sign in (-1, 1):
            with self.subTest(sign=sign):
                c = self.detect(lambda h: (sign*h > 2.7) & (sign*h <= 9))
                self.assertIn("SPARSE_BASELINE", c.flags)
                self.assertEqual(c.tier, "PASS_B")
                self.assertEqual(c.left_coverage < .35, sign == -1)
                self.assertEqual(c.right_coverage < .35, sign == 1)

    def test_failed_fit_cannot_pass(self):
        with patch.object(detector, "least_squares", side_effect=RuntimeError("failed")):
            c = self.detect()
        self.assertEqual(c.tier, "REJECT")
        self.assertIn("FIT_FAILED", c.flags)

    def test_solver_status_checked(self):
        for flag, tier in [("FIT_AT_BOUND", "PASS_B"), ("FIT_FAILED", "REJECT")]:
            def fit(*args, **kwargs):
                result = least_squares(*args, **kwargs)
                if flag == "FIT_FAILED":
                    result.success = False
                else:
                    result.active_mask[2] = 1
                return result

            with self.subTest(flag=flag), patch.object(detector, "least_squares", fit):
                candidate = self.detect()
                self.assertIn(flag, candidate.flags)
                self.assertEqual(candidate.tier, tier)
