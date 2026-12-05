# Paired consolidation 168: earlier work still needs the right reserve

Same frozen native implementation, same hard computational ceilings (90 child CPU-seconds and 120 wall-seconds per arm). The known far-interior layouts and two middle-interior goal placements each supplied 60 physical layout/access settings. Recorded wall times were 2.82 s retrospective and 3.47 s forward. This controls the executable comparison more closely than it matches scientific attention.

| Exact counts on the selected first-route policy | Retrospective (same far-interior cohort as 1680) | Forward (middle-interior roles) |
| --- | ---: | ---: |
| Exact scalar two-request first/late oracle | 35,049 | 51,472 |
| Shortest guarded first finish already suffices with scalar caps | 31,524 | 47,766 |
| Same direct finish also meets 35 first walks | 31,124 | 47,112 |
| Additional actual closed-alignment repairs with scalar caps | 3,453 | 3,706 |
| Additional repairs still possible on that fixed route with 35 first walks | **3,388** | **3,705** |
| Old route fits, but old route plus required alignment does not | **65** | **1** |
| Scalar misses even with alignment | 72 | 0 |
| Same total work as unaligned late repair, among scalar alignment repairs | 3,453 | 3,039 |

In both arms every one of the additional repairs cut by the walking reserve reaches the first guarded closure within the typed cap. In a far-layout witness, 12 pushes + 29 walks complete the first duty, then eight true walks create an affordable late stance. The first state costs 41 actions; the aligned state costs 49 (within 50) but 37 are ordinary walks. In the new middle geometry one route instead spends 14 pushes + 34 walks and needs two more true walks: exactly 50 actions, but 36 walks. The choice of work scope matters even without changing any action, forecast, body or held goal. These are candidate failures, not proofs no other first route could work. Across the new scalar recoveries the literal selected smallest-walk alignment sometimes adds total work (667 cases); the earlier exact conservation does not transfer universally. This observation does not establish that no other alignment conserves total work in those cases.

At independent first walk caps 20/25/30/35/40, surviving additional repairs are respectively 1,075/2,093/2,779/3,388/3,453 and 1,801/3,203/3,626/3,705/3,706. Full curves, per-setting counts and literal examples are in the archive. All distinct closure walks were independently checked by fixed-floor reach growth, and every counted candidate was stepped with separate physical push and walk accounting.

Retrospective origin: [1680](../../experiments/1680-native-paid-closed-alignment/README.md), pinned at a28cf1e58f7ae7da6bbf6dedc19f1be4906ee05e. The targeted redistribution is known resource-constrained shortest-path structure; contrast the general resource-label setting of [Irnich and Desaulniers](https://publications.polymtl.ca/52784/). What this contributes is a physical phase-separated witness: eventual affordable alternate work still fails when the earlier phase is unable to provide its walking portion. The forward check also defeats treating the retrospective work conservation as a generic identity. The comparison gives no reason for permanent resource reallocation. Reproduce in a clean directory with the evidence archive and `sh replay.sh`.
