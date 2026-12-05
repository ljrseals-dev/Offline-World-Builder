"""Jump physics model for 2D platformers.

Uses classic equations of motion under constant gravity.
All units are abstract grid cells and frames; tune to match your engine.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Tuple
import math


@dataclass(frozen=True)
class JumpParams:
    """Character movement parameters."""
    gravity: float = 0.5          # cells / frame²
    jump_velocity: float = -8.0   # initial upward velocity (negative y)
    run_speed: float = 3.0        # horizontal cells / frame
    max_fall_speed: float = 12.0
    coyote_frames: int = 3
    jump_buffer_frames: int = 3


class JumpModel:
    """Compute reachable landing positions from a standing start."""

    def __init__(self, params: JumpParams | None = None):
        self.params = params or JumpParams()

    def trajectory(
        self,
        start: Tuple[float, float],
        vx: float,
        frames: int = 60,
    ) -> list[Tuple[float, float]]:
        """Simulate a jump arc for a given horizontal velocity."""
        x, y = start
        vy = self.params.jump_velocity
        g = self.params.gravity
        points = []
        for _ in range(frames):
            points.append((x, y))
            x += vx
            vy = min(vy + g, self.params.max_fall_speed)
            y += vy
            if y > start[1] + 40:  # safety cutoff
                break
        return points

    def max_jump_height(self) -> float:
        """Theoretical max height from jump velocity and gravity."""
        v = abs(self.params.jump_velocity)
        g = self.params.gravity
        return (v * v) / (2.0 * g)

    def reachable_delta(
        self,
        dx: float,
        dy: float,
        tolerance: float = 0.6,
    ) -> bool:
        """
        Return True if a platform at relative (dx, dy) is reachable
        by a single jump from a standing start (simplified).
        """
        if dx < 0:
            dx = -dx
        # Time to reach horizontal distance at full run speed
        if self.params.run_speed <= 0:
            return False
        t = dx / self.params.run_speed
        # Vertical position after time t under jump
        # y(t) = v0*t + 0.5*g*t²   (v0 negative)
        y = self.params.jump_velocity * t + 0.5 * self.params.gravity * t * t
        # We can also run and jump later; for a first approximation
        # we accept if the landing height is within a reasonable window
        # of the target dy (negative dy = higher platform).
        return abs(y - dy) <= tolerance + 1.5 or (dy >= y - 0.5 and dy <= 2.0)

    def is_safe_gap(self, gap_width: float, height_diff: float = 0.0) -> bool:
        """Heuristic: can the character clear this gap?"""
        max_dist = self.params.run_speed * (2.0 * abs(self.params.jump_velocity) / self.params.gravity)
        return gap_width <= max_dist * 0.85 and height_diff > -self.max_jump_height()
