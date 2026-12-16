"""Timing and coverage regression tests. No downloads required."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from astropy.io import fits

from exoplanet_research.periods import Sector, load_sectors, measure_window, scan, trials


class PeriodTests(unittest.TestCase):
    def test_third_event_filters_integer_aliases(self):
        rows = list(trials([120, 100, 110.001], 4, 5))
        self.assertEqual([r[0] for r in rows], [10, 5])
        self.assertEqual(rows[0][2], {0, 1, 2})

    def test_opposite_uses_odd_half_cycles(self):
        rows = list(trials([1416.77258489, 4324.08020039], 10.4, 71, 142, True))
        self.assertEqual([max(known) for _, _, known in rows], list(range(41, 82, 2)))
        for period, spacing, _ in rows:
            self.assertAlmostEqual(period, 2 * spacing)

    def test_invalid_inputs(self):
        for events, duration, minimum, maximum, opposite in [
            ([1], 2, 3, None, False), ([1, 1], 2, 3, None, False),
            ([1, 2, 3], 2, 1, None, True), ([1, 2], 2, 0, None, False),
            ([1, np.nan], 2, 1, None, False), ([1, 3], 2, 2, 1, False),
            ([1, 2], 12, 1, None, True),
        ]:
            with self.subTest(events=events), self.assertRaises(ValueError):
                list(trials(events, duration, minimum, maximum, opposite))

    def test_known_centres_excluded_and_injected_depth_recovered(self):
        t = np.arange(-8000, 8001) / 720 + 100
        x = (t - 100) * 24
        shape = np.clip((5.2 - abs(x)) / (5.2 * .62), 0, 1)
        sector = Sector(2, 1 / 720, t, 100 + 3*x + .04*x*x - 1700*shape)
        rows = scan([sector], [90, 110], 10.4, 10)
        self.assertEqual(rows[0]["windows"], [])
        self.assertIsNone(rows[0]["largest_depth_ppm"])
        self.assertEqual(rows[1]["measured"], 1)
        self.assertAlmostEqual(rows[1]["largest_depth_ppm"], 1700)

    def test_missing_baseline_is_not_a_zero_depth_measurement(self):
        for minutes in (2, 10):
            t = np.arange(-1440, 1441, minutes) / 1440
            for mask in (t > -5/24, t < 5/24, abs(t) > 2/24, np.ones(len(t), bool)):
                s = Sector(4, minutes / 1440, t[mask], np.zeros(mask.sum()))
                result = measure_window(s, 0, 10.4)
                if mask.all():
                    self.assertEqual(result["depth_ppm"], 0)
                else:
                    self.assertEqual(result["status"], "insufficient")
                    self.assertIsNone(result["depth_ppm"])

    def test_fits_quality_and_tic_checks(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "tess-s0002-0000000000000123-0123-s_lc.fits"
            primary = fits.PrimaryHDU()
            primary.header.update(TICID=123, SECTOR=2)
            table = fits.BinTableHDU.from_columns([
                fits.Column(name="TIME", format="D", array=[1, 2, 3, 4]),
                fits.Column(name="PDCSAP_FLUX", format="D", array=[1., 2., np.nan, 1.]),
                fits.Column(name="QUALITY", format="J", array=[0, 4096, 0, 0]),
            ])
            table.header.update(BJDREFI=2457000, TIMESYS="TDB", TIMEDEL=1/720)
            fits.HDUList([primary, table]).writeto(path)
            sector, = load_sectors(path.parent, 123)
            np.testing.assert_array_equal(sector.time, [1, 4])
            with self.assertRaises(ValueError):
                load_sectors(path.parent, 999)
            fits.setval(path, "TICID", value=321)
            with self.assertRaisesRegex(ValueError, "Unexpected TIC"):
                load_sectors(path.parent, 123)
