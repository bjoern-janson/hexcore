# Study 3186 — Two genuine receipts are not a joint reservation

Both samples were truthful in the original history. Later, an authorized ordinary writer could make either pair unequal before the new job actually took both. In 30 of 108 clock/write fixtures per deadline arm, reusing the two old receipts admitted a false equality. The matched conventional atomic check-and-reserve and the native physical admission agreed exactly and made zero false admits. Zero false admits did not imply joint service: a lawful old write arriving during the real 15-tick hold could still miss its own deadline.

| Old slack (ticks) | Stale receipts | Fresh atomic / ordinary | Early physical hold | Global mutation check | Scoped mutation check | Read-only |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 54 | 54 | 54 | 39 | 54 | 0 |
| 2 | 54 | 54 | 54 | 39 | 54 | 0 |
| 15 | 78 | 78 | 90 | 63 | 78 | 0 |

Counts are fixtures with both actual on-time obligations satisfied in every conditioned initial world. Stale receipts additionally made the unsafe admits described above, so equal service counts do not establish equivalence. Early holding can take twelve more workable fixtures at high old slack, but does it by physically postponing some earlier writes, not by recognizing the future better. Global invalidation discards 15 otherwise feasible fixtures per slack even though the affected mutation need not touch the required equality. Scoped invalidation matches the fresh recheck in this one-flip model only; unrelated mutations and flips that cancel are distinct controls, not priced out of the platform.

The evaluator supplies disjoint candidate pairs and a bounded authorized-write family. The experiment is not a fairness or lock-free guarantee. The separate literal verifier recomputes 18,144 conditioned worlds across the arms; the guard stages fresh replay.
