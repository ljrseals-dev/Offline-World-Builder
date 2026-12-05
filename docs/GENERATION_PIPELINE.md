# Generation pipeline

1. **Seeded RNG** — all decisions flow from `GenerationParams.seed`.
2. **Critical path** — sequential platforms with controlled gaps and height changes, each verified reachable.
3. **Extra platforms** — optional side routes that do not break the main path.
4. **Hazards & enemies** — placed with density scaled by difficulty; never on the start or goal platforms in a way that blocks progress.
5. **Verification** — `verify_level_solvable` must return true; otherwise a minimal safe fallback is emitted.
6. **Export** — pure JSON with explicit schema version.
