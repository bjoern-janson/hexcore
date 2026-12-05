# 1744 · Physically signed feedback can find common support without a stored map

**Bounded positive on a genuinely ordered rail.** Each physically mounted receptor applies rightward pressure strictly below its own acceptance interval and leftward pressure strictly above it. The slider follows the net sign by a real half-step; if every role physically accepts, the slider stays. No endpoints are stored by the moving actuator, and no future role need be selected or predicted. The model still supplies actual directional coupling from each receptor over the full relevant setup rail and charges every paid position step.

| Real layout, cap 2 physical units | Joint feasible within travel | Correct signed feedback reaches it | Physical signs only within half step | Binary sweep starts toward nearest boundary |
|---|---:|---:|---:|---:|
| One accepting interval on a linear rail | 834 | 834 | 237 | 368 |
| One real arc per role on a closed dial | 7,458 | 5,688 | 2,184 | 5,022 |
| Two separate real faces per role on a rail | 11,669 | 9,406 | 4,998 | 9,089 |

The linear case matches exact minimum physical moves across all tested home/cap cases, including exact endpoint-only common support. On the disjoint-face and dial models, signed nearest actual face can mislead even when a feasible common setting is within reach; at the looser cap the binary sweep overtakes it in both settings. A stopped or zero-net actuator does not supply evidence that each role accepted. The explicit false-zero foil fabricates 1,086 false stops on the rail at cap two when no actually affordable common position exists. It is not included in the certified results.

**Why it works without remembered endpoints.** If a common interval exists and the slider is strictly to its left, at least one receptor is truly below its lower endpoint, and none is above its upper endpoint. All nonzero pressure agrees, and the same argument applies from the right. Genuine near-only pressure leaves the slider unmoved when no receptor happens to be physically near, despite affordable correct setup. The mechanism eliminates a memory of the map only because direction is supplied by actual geometry and contact across an extended physical domain. This is not a new bisection theorem, and the pressures are exact modeled physical responses rather than real hardware measurements.

**Replay.** Frozen protocol, exhaustive declared window triples, finite half-position dynamics, actual signed/binary movement and exact Fraction-based geodesic checks of recorded path and stop witnesses. Run `bash replay.sh` (Python 3).
