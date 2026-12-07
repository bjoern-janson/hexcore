# Study 3188 — The source is not lost just because it moved

During a shared-scratch excursion, the original old pair value still physically occupies data line 0. Paid current checks from that line, together with a real control read, exactly distinguish the safe insertion states at every boundary, without any snapshot of its past value. Testing only whether the two borrowed rails match is not enough: it allowed 240 unsafe exchanges across the frozen records, 200 on time. Knowing the control branch alone is safe if active cases are deferred, but cannot recover the smaller group where a real borrow took place and exchange still works.

| Old slack (ticks) | 0 | 1 | 2 | 3 | 6 | 12 |
|---:|---:|---:|---:|---:|---:|---:|
| Fixed ordinary exclusion | 128 | 128 | 128 | 192 | 256 | 384 |
| Real control only / anchor cut | 128 | 256 | 256 | 256 | 288 | 352 |
| Full physical check / matched ordinary | 128 | 256 | 256 | 272 | 304 | 356 |
| Hidden-state oracle, not executable | 280 | 280 | 280 | 304 | 332 | 384 |

The totals are joint on-time input/arrival records out of 384 per slack. The full check costs up to four paused ticks and requires physical access to the relocated evidence. These are frozen one-attempt policies: at generous slack, skipping checks entirely can be better. The result removes the need to keep a historical *copy* in this model, not the need for real observation, a maintained mapping of where the original values can be found, a stable pause, or timely physical authority. Matched ordinary checked borrowing ties. The literal verifier independently reproduced 18,432 outcomes and exact certification in the frozen scope.
