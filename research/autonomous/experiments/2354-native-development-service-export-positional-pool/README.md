# Study 2354 · Position can preserve reset information, if the pool has somewhere to put it

A pooled receiver can sometimes preserve the old distinction using **which actual slots are occupied**, without a separate trace. All 498 real handoffs complete in each pool setup. Within those same families:

| Real receiver | First-free: both reads / both returns | Prefer actual origin: both reads / both returns | Best fixed local priority: both reads / both returns |
| --- | ---: | ---: | ---: |
| 3 bays, empty | 76 / 74 | 498 / 390 | 498 / 390 |
| 3 bays, one reserved | 76 / 74 | 122 / 94 | 180 / 152 |
| 4 bays, empty, deeper acknowledgement | 76 / 72 | 498 / 230 | 498 / 232 |
| 4 bays, one reserved, deeper acknowledgement | 76 / 72 | 122 / 80 | 498 / 232 |

These are guarantees for either of two independently revealed work bits, tested separately within the absolute budget, **not** simultaneously returning both tokens. A genuine local rule can merely prefer the origin bay, then use an available bay if the preferred one is truly blocked. More flexible ordinary offline-designed local priorities close some of that gap; neither an actual stateful prefix controller nor a noncausal choice of any physical target position improves the measured exact upper. No stateful relevance estimator or future-role prediction is needed, but prior physical routing, writable slot selection, and a known feasible code are actual requirements.

The busy three-bay pool has two usable slots. At full occupancy there is just one possible terminal pose, even for an unlimited encoder; this limits exact two-bit recoverability to 180 families, despite all old packets completing. The additional physical bay restores the missing spatial room under contention; the deeper acknowledgement costs one tick *for every branch*, never a hidden timestamp. Thus both reads can recover in all 498, but actual future return can still be lower than the shallower empty three-bay run (232 vs 390). More stored options and timely use are not the same resource.

This is conventional position coding and receipt geometry, not an unexplained learning mechanism. Compared with 2353, the three-bit trace is unnecessary in an unobstructed pool for the declared read task, and can be capacity-essential in the fully occupied regime unless there is genuine room or a different separate physical carrier. Same-resource exact coding dominates the basic anonymous decoder but cannot escape the actual capacity constraint. All results checked with 19,920 independent exact feasibility/absence comparisons. Replay: `sh replay.sh [path-to-2353-evidence.zip]`.
