# 904 · The vacancy must physically reach both ends, but that is only a lower bound

A true simultaneous-board placement changes both endpoint
colors only by vacating both sites and reoccupying the last.
With one traveling hole initially at h, at least
`min[d(h,L)+d(L,R), d(h,R)+d(R,L)] + 1` genuine movement
events are necessary before charging both true contacts.
These d are distances in the real directed hole graph,
not distances through presumed shortcuts. For seven slots
one-sided passing gives left-to-right distance 6 and
right-to-left distance 3. Depending on the real stock, the
exact shortest double flip can pay another ten moves
beyond that bound; only 32/100 occupied-end starts in the
one-sided seven-slot arm attain it.

| Line slots | One-sided exact first sustained paired cap | Dense symmetric, same slots | One actual extra vacant notch, one-sided |
|---|---:|---:|---:|
| 5 | 8 | 6 | 8 |
| 6 | 9 | 7 | 8 |
| 7 | 10 | 7 | 8 |
| 8 | 11 | 8 | 8 |

A cap includes two actual endpoint contacts. It is the
first cap for *some* initial board to survive arbitrary
true paired requests indefinitely, not a guarantee from
every start. For the seven-slot line, adding genuine
symmetric return paths means sustained newly paired
service is already feasible at total seven events,
when one-sided passing needs ten. The same actual
inventory in a line with one extra real empty notch
can support the family at eight events with one-sided
passing, but not with ordinary moves alone. A plain line
or notch without a true passing mechanism has no
sustained arbitrary two-port core for any tested cap;
none of those tested occupied-end start states can
perform a double-color reversal. In the bound formula
a second distinct vacancy need not travel across both ends;
actual topology and stock still constrain its work.

**Interpretation.** Novelty defeat at the tighter clock is
not repaired by a better evaluator, more observation, or a more
favorable initial quote about options. Geometry, serial travel
and real interchangeable capacity determine the costs.
A second hole adds one physical site at the same color
inventory; dense symmetric bypass furnishes more genuine
affordances instead. Neither is free or evidence of
autonomous formation. Next remove the unused reverse links.

Replay all 20 exact graph cases, ordinary shortest-distance
paths and analytic-bound checks via `bash run.sh`.
