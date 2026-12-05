"""Reachability graph between platforms."""

from __future__ import annotations
from typing import List, Tuple, Dict, Set
from .jump import JumpModel, JumpParams


Platform = Tuple[int, int, int, int]  # x, y, w, h  (bottom-left origin, y up or down consistent)


class ReachabilityGraph:
    def __init__(self, jump_model: JumpModel | None = None):
        self.jump = jump_model or JumpModel()
        self.platforms: List[Platform] = []
        self.edges: Dict[int, List[int]] = {}

    def add_platform(self, x: int, y: int, w: int = 3, h: int = 1) -> int:
        idx = len(self.platforms)
        self.platforms.append((x, y, w, h))
        self.edges[idx] = []
        return idx

    def build(self) -> None:
        """Compute directed edges: i → j if player can jump from i to j."""
        n = len(self.platforms)
        for i in range(n):
            self.edges[i] = []
            ax, ay, aw, ah = self.platforms[i]
            # Take-off point roughly center-top of platform
            sx = ax + aw / 2.0
            sy = ay  # assuming y is top of solid
            for j in range(n):
                if i == j:
                    continue
                bx, by, bw, bh = self.platforms[j]
                # Landing target center of platform j
                tx = bx + bw / 2.0
                ty = by
                dx = tx - sx
                dy = ty - sy
                if self.jump.reachable_delta(dx, dy):
                    self.edges[i].append(j)

    def has_path(self, start: int, goal: int) -> bool:
        """BFS reachability."""
        if start == goal:
            return True
        visited: Set[int] = set()
        queue = [start]
        visited.add(start)
        while queue:
            cur = queue.pop(0)
            for nxt in self.edges.get(cur, []):
                if nxt == goal:
                    return True
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        return False


def is_reachable(
    platforms: List[Platform],
    start_idx: int,
    goal_idx: int,
    jump_model: JumpModel | None = None,
) -> bool:
    g = ReachabilityGraph(jump_model)
    for p in platforms:
        g.add_platform(*p)
    g.build()
    return g.has_path(start_idx, goal_idx)
