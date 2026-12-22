"""Positive controls and deliberate faults, all in memory."""

import csv, unittest
from unittest.mock import patch
import check as c
import section_check as v


class Sections(unittest.TestCase):
    def setUp(self):
        self.obs = v.read("measurements")
        self.a = v.read("section006")
        self.b = v.read("observations")

    def test_whole_extension(self):
        self.assertEqual(v.verify()["matrix"]["pairs"], 60)

    def test_area_plus_one(self):
        self.b["section"]["area"] += 1
        with (
            patch.object(c, "obs", self.b),
            self.assertRaisesRegex(ValueError, "area_abs"),
        ):
            c.check()

    def test_missing_ring(self):
        self.a[0].pop()
        with self.assertRaisesRegex(ValueError, "ring count"):
            v.checked_area(self.b["section"], self.a)

    def test_reverse_hole(self):
        self.a[0][1].reverse()
        with self.assertRaisesRegex(ValueError, "direction"):
            v.fan(self.a)

    def test_open_ring(self):
        self.a[0][0].pop()
        with self.assertRaisesRegex(ValueError, "open"):
            v.fan(self.a)

    def test_displaced_vertex(self):
        self.a[0][0][4][0] += 0.03
        with self.assertRaisesRegex(ValueError, "area_abs"):
            v.checked_area(self.b["section"], self.a)

    def test_square_axis(self):
        self.obs["box"]["theta"] = 0
        with self.assertRaisesRegex(ValueError, "unique"):
            v.controls(self.obs)

    def test_annulus(self):
        self.obs["annuli"][2]["ix"] *= 1.01
        with self.assertRaisesRegex(ValueError, "moment_abs"):
            v.controls(self.obs)

    def test_overlap(self):
        self.obs["windows"][0] = 40
        with self.assertRaisesRegex(ValueError, "area_abs"):
            v.windows(self.obs)

    def test_finite_instead_of_periodic(self):
        with (v.root / "inputs/matrix.csv").open(encoding="utf8") as f:
            data = list(csv.DictReader(f))
        data[2]["material_raw"] = 80
        with self.assertRaisesRegex(ValueError, "printed_abs"):
            v.matrix(data)

    def test_array_dimensions(self):
        with (v.root / "inputs/matrix.csv").open(encoding="utf8") as f:
            data = list(csv.DictReader(f))
        data[1]["size"] = "3x3x1"
        with self.assertRaisesRegex(ValueError, "array dimensions"):
            v.matrix(data)

    def test_mismatched_preset(self):
        with (v.root / "inputs/matrix.csv").open(encoding="utf8") as f:
            data = list(csv.DictReader(f))
        data[1]["parameters_mm_deg_count"] = '{"s":999}'
        with self.assertRaisesRegex(ValueError, "paired settings"):
            v.matrix(data)

    def test_rotation_sign(self):
        self.obs["transformed"][1]["xy"] *= -1
        with self.assertRaisesRegex(ValueError, "moment_abs"):
            v.rigid(v.fan(self.a), self.obs)

    def test_swapped_axes(self):
        self.obs["transformed"][2]["theta"] += 90
        with self.assertRaisesRegex(ValueError, "moment_abs"):
            v.rigid(v.fan(self.a), self.obs)

    def test_reversed_face(self):
        m = v.read("cubic033")
        m["faces"][0].reverse()
        with self.assertRaisesRegex(ValueError, "orientation"):
            v.mesh_check(m, v.read("exchanges")["033"]["stl"])

    def test_exchange_surface(self):
        ex = v.read("exchanges")
        ex["006"]["step"]["surface"] += 1
        with self.assertRaisesRegex(ValueError, "residual"):
            v.exchange(v.fan(self.a), self.obs, ex, v.read("refine033"))

    def test_wrong_depth(self):
        self.obs["depth"] = 9
        with self.assertRaisesRegex(ValueError, "area_abs"):
            v.exchange(
                v.fan(self.a), self.obs, v.read("exchanges"), v.read("refine033")
            )


if __name__ == "__main__":
    unittest.main()
