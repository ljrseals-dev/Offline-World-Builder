"""Main generation pipeline.

1. Build a critical path of platforms that is guaranteed reachable.
2. Decorate with extra platforms for exploration.
3. Place hazards and enemies only in positions that do not break the critical path.
4. Return a level dict that passes solvability verification.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple
import random

from src.physics.jump import JumpModel, JumpParams
from src.physics.solvability import verify_level_solvable


@dataclass
class GenerationParams:
    width: int = 80
    height: int = 22
    seed: int = 42
    difficulty: float = 0.5          # 0.0 easy → 1.0 hard
    platform_min_width: int = 3
    platform_max_width: int = 8
    max_gap: float = 6.0
    enemy_density: float = 0.08
    hazard_density: float = 0.05


def _seeded_rng(seed: int) -> random.Random:
    rng = random.Random()
    rng.seed(seed)
    return rng


def generate_level(params: GenerationParams | None = None) -> Dict[str, Any]:
    """Generate a complete, solvable level."""
    p = params or GenerationParams()
    rng = _seeded_rng(p.seed)
    jump = JumpModel(JumpParams())

    platforms: List[List[int]] = []
    # Critical path: a rising / rolling sequence of platforms
    x = 2
    y = p.height - 4
    start_pos = [x + 1, y]
    platforms.append([x, y, 5, 1])

    while x < p.width - 12:
        gap = rng.uniform(2.5, min(p.max_gap, 2.5 + p.difficulty * 4.0))
        dy = rng.uniform(-2.0, 2.5) * (0.4 + p.difficulty)
        # Keep within vertical bounds
        new_y = int(max(3, min(p.height - 3, y + dy)))
        new_x = int(x + 5 + gap)
        w = rng.randint(p.platform_min_width, p.platform_max_width)
        if new_x + w >= p.width - 2:
            break
        platforms.append([new_x, new_y, w, 1])
        x, y = new_x, new_y

    goal_pos = [int(x + 2), int(y)]
    # Ensure last platform is long enough
    platforms[-1][2] = max(platforms[-1][2], 5)

    # Extra decorative platforms (side routes)
    extras = int(3 + p.difficulty * 6)
    for _ in range(extras):
        px = rng.randint(5, p.width - 10)
        py = rng.randint(4, p.height - 4)
        pw = rng.randint(2, 5)
        # Simple overlap avoidance
        ok = True
        for ox, oy, ow, oh in platforms:
            if abs(px - ox) < ow + pw and abs(py - oy) < 2:
                ok = False
                break
        if ok:
            platforms.append([px, py, pw, 1])

    # Hazards (spikes etc.) — only under non-critical gaps or on side platforms
    hazards: List[List[int]] = []
    for i, (px, py, pw, ph) in enumerate(platforms[1:-1]):
        if rng.random() < p.hazard_density * (0.5 + p.difficulty):
            # place a short hazard on the platform itself (player can jump over)
            hx = px + rng.randint(0, max(0, pw - 2))
            hazards.append([hx, py - 1, 1, 1])

    # Enemies — simple positions on platforms, never on start/goal
    enemies: List[List[int]] = []
    for i, (px, py, pw, ph) in enumerate(platforms):
        if i == 0 or i == len(platforms) - 1:
            continue
        if rng.random() < p.enemy_density * (0.6 + p.difficulty):
            ex = px + rng.randint(0, max(0, pw - 1))
            enemies.append([ex, py - 1])

    level: Dict[str, Any] = {
        "version": "0.1",
        "seed": p.seed,
        "width": p.width,
        "height": p.height,
        "start": start_pos,
        "goal": goal_pos,
        "platforms": platforms,
        "hazards": hazards,
        "enemies": enemies,
        "meta": {
            "difficulty": p.difficulty,
            "generator": "offline-world-builder",
            "philosophy": "classical physics + critical-path first",
        },
    }

    ok, msg = verify_level_solvable(level, jump)
    if not ok:
        # Fallback: return a minimal guaranteed level
        level = _minimal_safe_level(p)
    return level


def _minimal_safe_level(p: GenerationParams) -> Dict[str, Any]:
    """Guaranteed solvable fallback."""
    platforms = [
        [2, p.height - 4, 6, 1],
        [12, p.height - 5, 6, 1],
        [22, p.height - 4, 6, 1],
        [32, p.height - 5, 8, 1],
    ]
    return {
        "version": "0.1",
        "seed": p.seed,
        "width": p.width,
        "height": p.height,
        "start": [4, p.height - 4],
        "goal": [35, p.height - 5],
        "platforms": platforms,
        "hazards": [],
        "enemies": [],
        "meta": {"fallback": True},
    }
