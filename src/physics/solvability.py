"""High-level solvability verification for a whole level."""

from __future__ import annotations
from typing import Any, Dict, List, Tuple
from .reachability import ReachabilityGraph, Platform
from .jump import JumpModel


def verify_level_solvable(level: Dict[str, Any], jump_model: JumpModel | None = None) -> Tuple[bool, str]:
    """
    Verify that a generated level dictionary is solvable.

    Expected level schema (simplified):
    {
      "width": int,
      "height": int,
      "start": [x, y],
      "goal": [x, y],
      "platforms": [[x, y, w, h], ...],
      "hazards": [[x, y, w, h], ...],   # optional
      "enemies": [[x, y], ...]          # optional
    }
    """
    platforms_raw = level.get("platforms", [])
    if not platforms_raw:
        return False, "no platforms"

    platforms: List[Platform] = [tuple(p) for p in platforms_raw]  # type: ignore

    start = level.get("start")
    goal = level.get("goal")
    if not start or not goal:
        return False, "missing start or goal"

    # Find nearest platform indices for start and goal
    def nearest(px: float, py: float) -> int:
        best = 0
        best_d = float("inf")
        for i, (x, y, w, h) in enumerate(platforms):
            cx = x + w / 2.0
            cy = y
            d = (cx - px) ** 2 + (cy - py) ** 2
            if d < best_d:
                best_d = d
                best = i
        return best

    start_idx = nearest(start[0], start[1])
    goal_idx = nearest(goal[0], goal[1])

    graph = ReachabilityGraph(jump_model)
    for p in platforms:
        graph.add_platform(*p)
    graph.build()

    if graph.has_path(start_idx, goal_idx):
        return True, "solvable"
    return False, "no path from start to goal under jump model"
