# 2212 · Exclusive late demands break the maximal-request shortcut

Study 2211's demands were nested, so a schedule for both supports could serve as a common prefix. This test substitutes two physically incompatible inserts for one socket. An insert starts at a real distinct source; pre-launch on the sole route is a commitment unless arrival can be held unseated. Across 7,560 exact fixtures:

| Interface | Both alternatives feasible to a clairvoyant scheduler | One robust contingent policy | Robust only with prework |
| --- | ---: | ---: | ---: |
| Irreversible seating on arrival | 6,095 | 4,726 | 0 |
| One unseated staging berth | 5,285 | 3,882 | 38 |
| Two unseated staging berths | 5,285 | 4,247 | 403 |

Immediate seating cannot use pre-notice insert launches in a robust policy. If the opposite demand is announced, the charged transfer still ends in irreversible wrong seating. One real berth sometimes helps by starting the slower insert and, only if wrong, paying to discard it before using the same berth for the faster alternative. Two berths remove that particular obstruction and improve robust feasibility over one in 365 fixtures. They do not universally dominate the unbuffered socket: their paid local commit tick loses 617 otherwise robust immediate cases, while the two-stage receiver wins 138 cases the immediate receiver cannot complete. These are counts on the exhaustive synthetic fixture, not estimates of actual demand frequencies.

One two-berth-only witness has all three route jobs taking one tick, h=2 and both deadlines 3. Transport the left and right inserts at ticks 0 and 1 while leaving them unseated. At notice select exactly one; on [2,3) the old route job and the physically distinct local commit both finish. One berth cannot contain that common prefix and still admit the needed branch. Both alternatives can nevertheless be handled individually with one berth if their identity is known beforehand.

The solver enumerates common nonpreemptive route prefixes and earliest legal continuations. The second implementation instead enumerates independent launch time sets, physically replays receiver reservations, arrivals, commits and discards, and intersects exact complete histories between worlds. It verifies all raw minima. Required prework costs 114 route ticks summed across the one-berth must-prework cases and 1,174 across the two-berth cases when there is no request; staged reservations are not free even when no insert is ultimately fitted. This is ordinary resource-aware contingent scheduling. The surviving point is that the authority to defer an irreversible action and the time/space needed to exercise that authority are distinct.
