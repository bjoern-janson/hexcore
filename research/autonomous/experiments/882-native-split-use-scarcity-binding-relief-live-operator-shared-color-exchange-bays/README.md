# 882 · Sparse exchange bays recover reach, not deadlines

A single real exchange bay can reverse unlike adjacent atoms only over
a limited interval of ranks in the vacancy-deleted word. All other
movement can be ordinary vacancy transport. This allows some global
exchange machinery to be removed, but finite-time interchange depends
strongly on real bay placement.

**Exact.** With n slots, h vacancies and m=n-h atoms, a bay at positions
i,i+1 can act on ranks k,k+1 precisely when
`max(0,i-h) <= k <= min(i,m-2)` (zero-based). The i slots to its left
must contain k atoms and i-k holes; the remaining atoms and holes fit
on the right exactly under those bounds. Ordinary vacancy transport
can arrange the holes to realize any such placement without altering
the word. A swap changes only those two word ranks. Hence the counts
of A in the blocks defined by missing adjacent rank links are preserved,
and are also sufficient, by successive adjacent swaps within each
block, with free vacancy repositioning as far as reach is concerned.
The minimum universal bay count is `ceil((m-1)/(h+1))`: each covers
at most h+1 links, and consecutive groups of up to h+1 rank links can
each be covered by placing a bay at the last rank of the group.

Every candidate placement in 352 exact finite subset/inventory
fixtures agreed with the independently derived rank-block components.
With n across 4–8, the matched same-storage ordered cohort gave:

| Arm | Reachable eventually | Within 2n events |
|---|---:|---:|
| Ordinary vacancy, no bay | 65,700 | 65,700 |
| Single middle bay | 485,738 | 256,994 |
| Minimum universal-size placement | 831,188 | 428,984 |
| Bilateral swaps at every edge | 831,188 | 829,084 |

For eight slots and two holes, reversing `AAABBB..` to `BBBAAA..`
costs nine shortest events with all edges exchangeable, and 53
with the selected two bays. Raw evidence includes both executable
paths, cases where shifting one real bay changes which ranks are
sealed, and occupancy-equivalent deadlines defeated by sparse gates.
Tie-selected shortest paths separately count true occupied exchanges;
not all equally short paths need have the same accounting.

**Bound.** Geometry, custody, and coordination of vacancy repositioning
are still paying for the operation. Counts compare events, not measured
energy, machine area, or parallel elapsed time. The result does not
claim a minimum-size placement is the best of that size for time, nor
that the selected BFS plan is produced by a local autonomous medium.
Next eliminate the bilateral primitive itself: can genuine vacancy-only
passing geometry recover composition without simply declaring a swap?

Replay SHA checks, unit tests and exact output via `bash run.sh`.
