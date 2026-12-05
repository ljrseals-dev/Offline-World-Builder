"""Basic offline tests."""

from src.generator import generate_level, GenerationParams
from src.physics import verify_level_solvable
from src.export import level_to_ascii


def test_deterministic():
    p = GenerationParams(seed=123, width=60, height=18)
    a = generate_level(p)
    b = generate_level(p)
    assert a["platforms"] == b["platforms"]
    assert a["start"] == b["start"]
    assert a["goal"] == b["goal"]


def test_solvable():
    level = generate_level(GenerationParams(seed=7, width=50, height=16))
    ok, msg = verify_level_solvable(level)
    assert ok, msg


def test_ascii_preview():
    level = generate_level(GenerationParams(seed=1, width=40, height=12))
    text = level_to_ascii(level)
    assert "S" in text or "G" in text or "#" in text
