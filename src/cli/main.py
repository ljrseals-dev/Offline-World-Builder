"""Command-line interface for Offline World Builder."""

from __future__ import annotations
import argparse
import sys
from pathlib import Path

from src.generator import generate_level, GenerationParams
from src.export import save_level, load_level, level_to_ascii
from src.physics import verify_level_solvable


def cmd_generate(args: argparse.Namespace) -> int:
    params = GenerationParams(
        width=args.width,
        height=args.height,
        seed=args.seed,
        difficulty=args.difficulty,
    )
    level = generate_level(params)
    out = Path(args.out)
    save_level(level, out)
    print(f"Generated level → {out}")
    print(f"  platforms: {len(level['platforms'])}")
    print(f"  hazards:   {len(level.get('hazards', []))}")
    print(f"  enemies:   {len(level.get('enemies', []))}")
    ok, msg = verify_level_solvable(level)
    print(f"  solvable:  {ok} ({msg})")
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    level = load_level(args.level)
    ok, msg = verify_level_solvable(level)
    print(f"solvable: {ok}")
    print(f"detail:   {msg}")
    return 0 if ok else 1


def cmd_preview(args: argparse.Namespace) -> int:
    level = load_level(args.level)
    print(level_to_ascii(level))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="owb",
        description="Offline World Builder — deterministic solvable platformer levels",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    g = sub.add_parser("generate", help="Generate a new level")
    g.add_argument("--seed", type=int, default=42)
    g.add_argument("--width", type=int, default=80)
    g.add_argument("--height", type=int, default=22)
    g.add_argument("--difficulty", type=float, default=0.5)
    g.add_argument("--out", type=str, default="data/samples/level.json")
    g.set_defaults(func=cmd_generate)

    v = sub.add_parser("validate", help="Check solvability of a level file")
    v.add_argument("level", type=str)
    v.set_defaults(func=cmd_validate)

    p = sub.add_parser("preview", help="ASCII preview of a level")
    p.add_argument("level", type=str)
    p.set_defaults(func=cmd_preview)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
