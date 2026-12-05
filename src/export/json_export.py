"""JSON serialization and simple ASCII preview."""

from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict


def save_level(level: Dict[str, Any], path: str | Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(level, f, indent=2)


def load_level(path: str | Path) -> Dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as f:
        return json.load(f)


def level_to_ascii(level: Dict[str, Any]) -> str:
    """Render a crude but readable ASCII map."""
    w = int(level.get("width", 40))
    h = int(level.get("height", 20))
    grid = [[" " for _ in range(w)] for _ in range(h)]

    for plat in level.get("platforms", []):
        x, y, pw, ph = int(plat[0]), int(plat[1]), int(plat[2]), int(plat[3])
        for dx in range(pw):
            for dy in range(ph):
                gx, gy = x + dx, y + dy
                if 0 <= gx < w and 0 <= gy < h:
                    grid[h - 1 - gy][gx] = "#"

    for item in level.get("hazards", []):
        x, y = int(item[0]), int(item[1])
        if 0 <= x < w and 0 <= y < h:
            grid[h - 1 - y][x] = "^"

    for item in level.get("enemies", []):
        x, y = int(item[0]), int(item[1])
        if 0 <= x < w and 0 <= y < h:
            grid[h - 1 - y][x] = "E"

    start = level.get("start", [0, 0])
    sx, sy = int(start[0]), int(start[1])
    if 0 <= sx < w and 0 <= sy < h:
        grid[h - 1 - sy][sx] = "S"

    goal = level.get("goal", [0, 0])
    gx, gy = int(goal[0]), int(goal[1])
    if 0 <= gx < w and 0 <= gy < h:
        grid[h - 1 - gy][gx] = "G"

    lines = ["".join(row) for row in grid]
    return "\n".join(lines)
