"""Source, geometry, and conditional-transfer regression checks."""

import math
import os
from pathlib import Path
import tempfile
import unittest

import numpy as np

import regions as r


class RegionChecks(unittest.TestCase):
    def test_h16_transcription_and_guards(self):
        regions, summaries = r.load_h16()
        self.assertEqual(sum(map(len, regions.values())), 187)
        self.assertEqual(len(regions["N1365"]), 11)
        self.assertEqual(
            {q.name for q in regions["N1365"]},
            {
                "H01",
                "H02",
                "H03",
                "H06",
                "H07",
                "H08",
                "H09",
                "H11",
                "H12",
                "H13",
                "H16",
            },
        )
        self.assertEqual(summaries["N1365"], (9.343, -0.046, 0.004, ""))
        self.assertEqual(regions["N1365"][4].r_kpc, 2.11)
        self.assertEqual(regions["N1365"][4].z94, 9.354)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.csv"
            path.write_bytes(b"not the pinned source")
            with self.assertRaisesRegex(ValueError, "unverified"):
                r.checked(path, r.HASHES[r.H16])

    @unittest.skipUnless(os.getenv("H16_SOURCE"), "original H16 TSV required")
    def test_original_vizier_science_rows(self):
        source = Path(os.environ["H16_SOURCE"])
        r.verify_h16_source(source)
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "bad.tsv"
            bad.write_text(
                source.read_text().replace("10.49\t 8.730", "10.49\t 8.731", 1)
            )
            with self.assertRaisesRegex(ValueError, "science mismatch"):
                r.verify_h16_source(bad)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 Table 2 required")
    def test_n1365_fixed_center_transfer(self):
        transfer = r.n1365_transfer(Path(os.environ["R22_INPUTS"]))
        self.assertEqual((len(transfer.regions), len(transfer.stars)), (11, 46))
        self.assertEqual((transfer.stars[0].row, transfer.stars[-1].row), (381, 426))
        self.assertEqual(
            (transfer.stars[0].name, transfer.stars[-1].name), ("72773", "101731")
        )
        self.assertEqual(transfer.geometry.pa_deg, 32)
        self.assertEqual(transfer.geometry.inclination_deg, 44)
        self.assertAlmostEqual(transfer.geometry.ra0_deg, 53.4016666667, places=9)
        self.assertAlmostEqual(transfer.geometry.dec0_deg, -36.1402777778, places=9)
        self.assertAlmostEqual(
            transfer.geometry.scale_kpc_per_arcsec, 0.08420825287, places=9
        )
        errors = [
            transfer.geometry.radius_kpc(q.ra_deg, q.dec_deg) - q.r_kpc
            for q in transfer.regions
        ]
        self.assertLess(math.sqrt(np.mean(np.square(errors))), 0.00337)
        self.assertAlmostEqual(transfer.t_profile.at3, 0.41050344336, places=7)
        self.assertAlmostEqual(transfer.t_profile.slope, -0.04413822578, places=7)
        self.assertLess(transfer.t_profile.rmse, 5e-6)
        self.assertEqual(sum(2.11 <= q.r_kpc <= 17.67 for q in transfer.stars), 36)
        self.assertAlmostEqual(float(transfer.t_at(12.64)), -0.014989053, places=6)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 Table 2 required")
    def test_seven_host_leave_one_out_and_all_host_limits(self):
        inputs = Path(os.environ["R22_INPUTS"])
        rows = {q["host"]: q for q in r.diagnostics(inputs)}
        self.assertEqual(len(rows), 15)
        selected = [rows[host] for host in r.SEVEN]
        self.assertEqual(sum(q["n_star"] for q in selected), 410)
        self.assertTrue(all(q["n_unique"] >= 9 and not q["h16_flag"] for q in selected))
        self.assertGreater(min(q["loo_geom_rmse_kpc"] for q in selected), 0.0018)
        self.assertLess(max(q["loo_geom_rmse_kpc"] for q in selected), 0.0086)
        self.assertLess(max(q["t_rmse_dex"] for q in selected), 0.00067)
        offsets = [q["offset_hii_minus_t"] for q in selected]
        self.assertGreater(min(offsets), 8.916)
        self.assertLess(max(offsets), 8.9201)
        self.assertAlmostEqual(float(np.median(offsets)), 8.918212, places=5)
        slope_rms = math.sqrt(
            np.mean([(q["hii_ols_slope"] - q["t_slope"]) ** 2 for q in selected])
        )
        self.assertAlmostEqual(slope_rms, 0.00144109, places=6)
        cross_host = math.sqrt(
            sum(q["n_star"] * q["loo_host_t_rmse_dex"] ** 2 for q in selected) / 410
        )
        self.assertAlmostEqual(cross_host, 0.00315068, places=6)

        self.assertGreater(rows["N1309"]["loo_geom_rmse_kpc"], 5)
        self.assertEqual(rows["N1448"]["n_unique"], 5)
        self.assertTrue(math.isnan(rows["N1448"]["loo_geom_rmse_kpc"]))
        self.assertGreater(rows["N4258"]["t_rmse_dex"], 0.005)
        self.assertGreater(
            abs(rows["N3021"]["hii_ols_slope"] - rows["N3021"]["t_slope"]), 0.08
        )
        for host in ("N3447", "N3972", "U9391"):
            self.assertEqual(rows[host]["h16_flag"], "f")
            self.assertGreater(rows[host]["hii_ols_slope"], 0)
            self.assertLess(rows[host]["t_slope"], 0)

    @unittest.skipUnless(os.getenv("R22_INPUTS"), "pinned R22 Table 2 required")
    def test_n1448_nonidentifiability(self):
        inputs = Path(os.environ["R22_INPUTS"])
        regions = r.load_h16()[0]["N1448"]
        stars = r.load_r22_stars(inputs)["N1448"]
        aliases = r.n1448_aliases(regions, stars)
        self.assertEqual(len({(q.ra_deg, q.dec_deg) for q in regions}), 5)
        for geometry, _ in aliases:
            error = np.array(
                [geometry.radius_kpc(q.ra_deg, q.dec_deg) - q.r_kpc for q in regions]
            )
            self.assertLess(math.sqrt(np.mean(error * error)), 1e-8)
        self.assertAlmostEqual(aliases[0][0].pa_deg, 41.01206, places=3)
        self.assertAlmostEqual(aliases[1][0].pa_deg, 97.65061, places=3)
        self.assertLess(aliases[0][1].rmse, 0.00022)
        self.assertGreater(aliases[1][1].rmse, 0.034)


if __name__ == "__main__":
    unittest.main()
