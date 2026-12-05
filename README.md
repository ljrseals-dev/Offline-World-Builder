# Offline World Builder

**Local-first procedural world/level generator for 2D platformers**  
(Mega Man / Super Mario style) with guaranteed playability.

Designed to work offline with classical reasoning principles (inspired by [ljrseals-dev/5-Senses](https://github.com/ljrseals-dev/5-Senses)) and to produce data consumable by modular C++20 engine foundations (inspired by [ljrseals-dev/game-engine-docs](https://github.com/ljrseals-dev/game-engine-docs)).

- **Fully offline** by default — no network calls, no telemetry.
- Deterministic generation when seeded.
- Physics-aware platform placement using jump-arc reachability.
- Strategic obstacle/enemy placement that never makes the critical path impossible.
- Clean export formats for engines, editors, and offline agents.
- Agent-friendly documentation (`AGENTS.md`, `llms.txt`, architecture notes).

## Quick start

```bash
# Python 3.10+ recommended
python -m venv .venv
source .venv/bin/activate   # or Windows equivalent
pip install -e ".[dev]"

# Generate a level
python -m src.cli generate --seed 42 --width 80 --height 20 --out data/samples/level_42.json

# Validate solvability
python -m src.cli validate data/samples/level_42.json

# Export a simple ASCII preview
python -m src.cli preview data/samples/level_42.json
```

## Design principles

1. **Local-first / offline-first** — everything runs without network.
2. **Provenance & determinism** — every generation is reproducible from seed + parameters.
3. **Playability first** — a critical path is constructed and verified before decoration.
4. **Classical over black-box** — explicit rules, physics equations, and search rather than opaque models.
5. **Engine-agnostic output** — JSON + simple binary-friendly layouts that a C++ engine (or any other) can ingest.
6. **Agent-ready** — documentation and contracts written so offline coding agents can continue work safely.

## Repository layout

```
offline-world-builder/
├── AGENTS.md              # Hard rules for coding agents
├── llms.txt               # Machine-readable entry index
├── README.md
├── pyproject.toml
├── docs/
│   ├── ARCHITECTURE.md
│   ├── PHYSICS.md
│   ├── GENERATION_PIPELINE.md
│   └── EXPORT_FORMAT.md
├── src/
│   ├── generator/         # Core procedural generator
│   ├── physics/           # Jump arcs, reachability, solvability
│   ├── export/            # JSON / engine-ready exporters
│   └── cli/               # Command-line interface
├── data/samples/
├── tests/
└── scripts/
```

## License

MIT. See `LICENSE`.

This project is an original design inspired by the offline-first and classical-AI philosophy of 5-Senses and the modular, agent-documented style of game-engine-docs. It is not affiliated with those repositories or their author beyond shared design values.
