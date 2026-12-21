"""Run with Python from a source checkout."""

import sys
from itertools import pairwise
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from riskmotion.ego_motion import Position, estimate_motion

if __name__ == "__main__":
    samples = [Position(0, 0, 0), Position(0.1, 0, 1.2), Position(0.3, 0.6, 3.2)]
    for start, end in pairwise(samples):
        motion = estimate_motion(start, end)
        angle = motion.direction_deg
        direction = "stationary" if angle is None else f"{angle:.1f} deg"
        print(f"{end.t_s:.1f} s | {motion.speed_mps:.2f} m/s | "
              f"{motion.speed_mps * 3.6:.1f} km/h | {direction}")
