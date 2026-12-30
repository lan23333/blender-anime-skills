"""Read-only section diagnostics using synthetic meshes, independent of Blender."""
from pathlib import Path
import runpy
import unittest

engine = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                        "plugins/blender-anime/skills/neck/scripts/neck_profile.py"))
measure = engine["measure"]


def tube(widths, offsets=(0, 0, 0), closed=True):
    vertices, triangles = [], []
    for z, (width, offset) in enumerate(zip(widths, offsets)):
        vertices.extend((offset + x*width/2, y, z) for x, y in
                        [(-1, -1), (1, -1), (1, 1), (-1, 1)])
        if z:
            for i in range(4 if closed else 3):
                a, b = 4*(z-1)+i, 4*(z-1)+(i+1)%4
                triangles.extend([(a, b, b+4), (a, b+4, a+4)])
    return vertices, triangles


class ProfileTest(unittest.TestCase):
    def test_middle_pinches_and_ring_vertex(self):
        data = measure(*tube([6, 4, 6]), 0, 1.75, 8, "-Y")
        self.assertEqual(data["width_drop"], dict(amount=2, start_z=0, end_z=1))
        self.assertEqual(data["sections"][4]["width"], 4)
        self.assertAlmostEqual(data["sections"][1]["width"], 5.5)
        self.assertEqual(measure(*tube([4, 5, 6]), 0, 1.75, 8, "-Y")["width_drop"]["amount"], 0)

    def test_center_moves_at_constant_width(self):
        mesh = tube([4]*3, offsets=[0, 1, 0])
        rows = measure(*mesh, 0, 1.5, 4, "-Y")["sections"]
        self.assertEqual([r["width"] for r in rows], [4]*4)
        self.assertEqual([r["center_x"] for r in rows], [0, .5, 1, .5])
        self.assertEqual((rows[2]["left"], rows[2]["right"]), (-1, 3))
        for facing, expected in [("+X", (2, 3)), ("-X", (2, 1)), ("+Y", (4, 1))]:
            mid = measure(*mesh, 0, 1.5, 4, facing)["sections"][2]
            self.assertEqual((mid["width"], mid["front"]), expected)

    def test_do_not_bridge_invalid_samples(self):
        v, f = tube([4]*3)
        double = (v+v, f+[tuple(i+len(v) for i in face) for face in f])
        for mesh, state in [(tube([4]*3, closed=False), "open_or_branched"), (double, "multiple"),
                            ((v, f), "empty"), (tube([0]*3), "degenerate")]:
            result = measure(*mesh, -.25, 1.5, 8, "-Y")
            self.assertIsNone(result["width_drop"])
            self.assertIn(state, [r["status"] for r in result["sections"]])
            if state != "empty":
                self.assertIsNone(measure(*mesh, .25, 1, 4, "-Y")["width_drop"])

    def test_invalid_range(self):
        for low, high, samples in [(1, 1, 4), (1, 2, 1), (0, float("inf"), 101)]:
            with self.assertRaises(ValueError):
                measure(*tube([4]*3), low, high, samples, "-Y")


if __name__ == "__main__":
    unittest.main()
