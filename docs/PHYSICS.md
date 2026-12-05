# Physics model

## Jump equations

Under constant gravity \(g\):

\[
x(t) = x_0 + v_x t
\]
\[
y(t) = y_0 + v_y t + \frac12 g t^2
\]

Default parameters (tunable in `JumpParams`):

- `gravity` = 0.5
- `jump_velocity` = -8.0 (upward)
- `run_speed` = 3.0

Maximum theoretical height:

\[
h = \frac{v_y^2}{2g}
\]

## Reachability

A platform B is considered reachable from platform A if the relative offset \((\Delta x, \Delta y)\) satisfies a simplified landing window derived from the jump trajectory at full run speed.

The full graph is built once, then BFS answers path queries.

## Guarantees

The generator first builds a chain of platforms where each consecutive pair is accepted by the reachability test. Only after that chain exists are decorative platforms, hazards, and enemies added. The final level is re-checked with the same model.
