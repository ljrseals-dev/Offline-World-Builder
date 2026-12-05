# Architecture

## High-level flow

```
GenerationParams + seed
        │
        ▼
┌───────────────────┐
│  Critical path    │  ← platforms placed so each is reachable from previous
│  construction     │     under JumpModel
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│  Decoration       │  ← extra platforms, hazards, enemies
│  (constrained)    │     never disconnect critical path
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│  Solvability      │  ← ReachabilityGraph + BFS
│  verification     │
└─────────┬─────────┘
          │
          ▼
     Level dict → JSON / engine export
```

## Module boundaries

| Module | Responsibility | Depends on |
|--------|----------------|------------|
| `physics.jump` | Equations of motion, jump arcs | none |
| `physics.reachability` | Platform graph + BFS | jump |
| `physics.solvability` | Level-wide check | reachability |
| `generator.pipeline` | Critical path + decoration | physics |
| `export` | Serialization & preview | none |
| `cli` | User entry points | all |

## Offline contract

- No `requests`, `urllib`, sockets, or external model calls.
- All randomness goes through `random.Random(seed)`.
- All intermediate state is pure data (lists, dicts, dataclasses).

## Relationship to sibling projects

- **5-Senses style**: classical, explicit, local-first reasoning; provenance via seed + parameters.
- **game-engine-docs style**: modular, agent-documented, headless-friendly data contracts that a C++ engine can later consume.
