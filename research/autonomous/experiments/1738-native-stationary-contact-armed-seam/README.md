# 1738 · Remove the first-stage clock; renew from actual contact

**Recurrent improvement, not permanent-open equivalence.** Use the exact same 200 matched physical cases as 1737. Remove its controller-like restriction that only the first real arrival can arm the seam. The stationary local rule listens for the same authentic positive tagged arrival after any request. A tag already sitting in its requested target cannot emit a new arrival. Recurrent policies preserve the actual last body/stock positions and one latch state.

| Physical control rule | Online 2 | Online 3 | Online 4 |
|---|---:|---:|---:|
| Edge permanently open | 200 | 88 | 72 |
| No edge access | 0 | 0 | 0 |
| Phase-controlled opening after first closure, even without contact | 192 | 56 | 40 |
| Prior physical first-arrival trigger only | 192 | 16 | 16 |
| Stationary true arrival opens and holds | 192 | 40 | 24 |
| Same stationary rule, consume opening on one true crossing | 192 | 40 | 24 |
| Same trigger, expire held opening at next nominal service closure | 192 | 0 | 0 |
| Stationary real opening with one paid additional switch step | 104 | 24 | 16 |
| Stationary retained opening for ordinary stock only | 192 | 32 | 16 |

Removing the first-stage exception recovers 24 additional guaranteed 3-request cases and 8 additional guaranteed 4-request cases, but remains behind a permanently open seam. In this cohort the consumed gate matches held-open renewal case-for-case, not merely in totals (it does not add transitions the held gate lacks). Its latch must nevertheless be included in the dynamical state; a changed gate at identical body positions is not a virtual reset. Expiring by nominal phase rather than actual use destroys every long-horizon recovery in this cohort. At three/four requests, the two-request substitution of stock-only passage is no longer exact.

**Resource accounting.** The seam, actual one-hop physical coupling, ordinary clearance, occupancy, and physical gate state all remain; only the instruction to listen during a designated first stage was removed. Paying one move per true opening leaves fewer affordances with the same inference. In the paid assay, the checker preserves path duration as well as coordinates/gate state; short and long arrivals at the same spot can differ in ability to actually arm. The consumptive model verifies every changed edge passage opens before crossing and physically clears afterward; later opening from real contact may refill it, but a preexisting point in space does not do so.

**Reproduction.** Frozen protocol, immutable registered pair source, exact latch dynamics, budget comparison and independently regenerated winning/defeating policy trees are included. Run `bash replay.sh` (Python 3). The equivalence of one use and held-open renewal is a finite result, not a general statement about repeated passages.
