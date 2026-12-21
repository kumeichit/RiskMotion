"""Interval velocity in a fixed right-forward ground plane."""

from dataclasses import dataclass
from math import atan2, degrees, hypot, isfinite


@dataclass(frozen=True)
class Position:
    t_s: float
    x_m: float
    z_m: float


@dataclass(frozen=True)
class Motion:
    vx_mps: float
    vz_mps: float

    @property
    def speed_mps(self) -> float:
        return hypot(self.vx_mps, self.vz_mps)

    @property
    def direction_deg(self) -> float | None:
        """Direction of travel, positive right. Undefined at rest."""
        if self.speed_mps == 0:
            return None
        return degrees(atan2(self.vx_mps, self.vz_mps))


def estimate_motion(start: Position, end: Position) -> Motion:
    """Return mean velocity between two time-ordered positions."""
    for point in (start, end):
        if not all(isfinite(v) for v in (point.t_s, point.x_m, point.z_m)):
            raise ValueError("Expected finite times and coordinates")
    dt = end.t_s - start.t_s
    if dt <= 0:
        raise ValueError("Timestamps must increase")
    return Motion((end.x_m - start.x_m) / dt, (end.z_m - start.z_m) / dt)
