# Export format

```json
{
  "version": "0.1",
  "seed": 42,
  "width": 80,
  "height": 22,
  "start": [x, y],
  "goal": [x, y],
  "platforms": [[x, y, w, h], ...],
  "hazards": [[x, y, w, h], ...],
  "enemies": [[x, y], ...],
  "meta": { ... }
}
```

Coordinates use a bottom-left origin style consistent with many 2D engines (y increases upward in the logical model; ASCII preview flips for display).

A C++ engine following the game-engine-docs modular style can ingest this JSON (or a later binary variant) into its ECS / tile / physics systems without any network dependency.
