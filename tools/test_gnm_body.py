"""Offline numerical checks, no external asset or Blender required."""
from pathlib import Path
import runpy
import unittest
import numpy as np

audit = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           "plugins/blender-anime/skills/corrections/scripts/gnm_body.py"))


class ProfileTest(unittest.TestCase):
    def cylinder(self, count=48, scale=1, cut=False):
        angle = np.arange(count)*2*np.pi/count
        ring = np.column_stack((np.cos(angle), np.sin(angle), np.zeros(count)))
        points = np.vstack([ring, ring+[0, 0, 5]]) * scale
        edges = np.arange(2*count).reshape(2, -1).T
        weights = np.ones(2*count)
        if cut:
            weights[points[:, 0] < 0] = 0
        return audit["profile"](points, edges, weights, np.zeros(3), np.array([0,0,5])*scale)

    def test_width(self):
        np.testing.assert_allclose(self.cylinder()["width"], [2]*5)

    def test_missing(self):
        for row in (self.cylinder(count=4), self.cylinder(cut=True)):
            self.assertEqual(row["width"], [None]*5)

    def test_scale(self):
        pair = lambda row: {"UpperArm_L": row, "UpperArm_R": row}
        base = pair(self.cylinder())
        scaled = pair(self.cylinder(scale=2))
        result = audit["compare"](base, scaled, scaled)["UpperArm_R"]
        self.assertEqual(result["normalized_vs_gnm_pct"], [0]*5)
        self.assertEqual(result["evaluated_vs_rest_pct"], [100]*5)

    def test_checksum(self):
        with self.assertRaises(ValueError):
            audit["reference"](Path(__file__))


if __name__ == "__main__":
    unittest.main()
