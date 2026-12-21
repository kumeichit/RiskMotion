import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from riskmotion.ego_motion import Position, estimate_motion


class MotionTests(unittest.TestCase):
    start = Position(0, 0, 0)

    def test_forward(self):
        m = estimate_motion(self.start, Position(0.1, 0, 1.2))
        self.assertAlmostEqual(m.speed_mps * 3.6, 43.2)
        self.assertEqual(m.direction_deg, 0)

    def test_shifted_origin_and_uneven_spacing(self):
        m = estimate_motion(Position(1, 5, 9), Position(1.5, 6.5, 11))
        self.assertEqual((m.vx_mps, m.vz_mps, m.speed_mps), (3, 4, 5))
        self.assertAlmostEqual(m.direction_deg, 36.86989765)

    def test_left(self):
        self.assertEqual(estimate_motion(self.start, Position(1, -2, 0)).direction_deg, -90)

    def test_stop(self):
        m = estimate_motion(self.start, Position(1, 0, 0))
        self.assertEqual(m.speed_mps, 0)
        self.assertIsNone(m.direction_deg)

    def test_invalid_time(self):
        for t in (0, -1, float("nan")):
            with self.assertRaises(ValueError):
                estimate_motion(self.start, Position(t, 0, 0))

    def test_invalid_coordinate(self):
        with self.assertRaises(ValueError):
            estimate_motion(self.start, Position(1, float("inf"), 0))
