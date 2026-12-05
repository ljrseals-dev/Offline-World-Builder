# AGENTS.md — Offline World Builder

Hard rules for any coding agent (human or offline LLM) working in this repository.

## Non-negotiable constraints

1. **Offline-first**  
   No network calls, no telemetry, no external model APIs at runtime or in tests. All generation and validation must work with zero connectivity.

2. **Determinism**  
   Given the same seed + parameters, the generator must produce identical output. Randomness is only allowed through a seeded PRNG.

3. **Playability contract**  
   Every generated level must contain at least one verified solvable path from start to goal under the documented physics model. Never ship a level that fails the solvability checker.

4. **No stubs or TODOs in committed code**  
   Incomplete features stay on branches or are explicitly marked experimental. Main branch must compile/run and pass tests.

5. **Classical / explicit first**  
   Prefer rule-based, physics-equation, and search-based methods over opaque learned models. If a modern model is added later, it must be an optional plugin that can be disabled.

6. **Documentation is part of the contract**  
   Changing module boundaries, physics constants, or export formats requires updating the corresponding docs in the same change.

## Module workflow

- Before editing a module, read its public interface and the relevant section in `docs/ARCHITECTURE.md` and `docs/PHYSICS.md`.
- Keep generator logic, physics verification, and export code separated.
- All public functions should have type hints and short docstrings.
- Tests must cover: generation determinism, reachability, solvability of generated levels, and export round-trips.

## Verification gate

Before considering a change complete:

```bash
python -m pytest tests/ -q
python -m src.cli generate --seed 123 --out /tmp/test_level.json
python -m src.cli validate /tmp/test_level.json
```

Both generation and validation must succeed.

## Reading order for new agents

1. `llms.txt`
2. `README.md`
3. `docs/ARCHITECTURE.md`
4. `docs/PHYSICS.md`
5. `docs/GENERATION_PIPELINE.md`
6. `src/generator/` and `src/physics/`
