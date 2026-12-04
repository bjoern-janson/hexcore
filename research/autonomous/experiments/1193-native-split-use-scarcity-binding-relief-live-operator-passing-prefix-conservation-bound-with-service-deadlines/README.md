# In a queued medium, a single hard pocket eliminates the allocation selector

With one physical slot, one local source and all old work
queueable until the terminal deadline, define U as arrived stock,
D as old requests so far and L as previous drain losses. At a
drain the exposed stock is at least U minus D minus one minus L
for every policy. Park-first keeps exactly the positive part of
that quantity exposed because it promptly serves old requests
from nonparked stock. When its count grows by one, any competitor
that was still tied must also lose one; a competitor that had
already lost more cannot become better at that drain. Thus
park-first minimizes every prefix's cumulative loss. At the end,
it also keeps a pocket and services all old requests exactly when
U is at least D plus one plus L. The proof uses common resources
and service that can genuinely queue.

Exhaustive trajectories corroborate the proof: both the simple
rule and full lookahead succeed for 1,274 of 2,679 orders. With
real instantaneous deadlines, park-first achieves 287 and exact
policies achieve 677. Minimal counterexample: first delivery parks
one unit, immediately expiring old demand arrives, then a second
unit comes. Keeping the first unit parked misses the old job.
Withdrawing it and parking the second instead succeeds.
 
The terminal-only allocation logic is genuinely unnecessary
under the stated conservation conditions. The protected slot and
the ability to queue old work are not eliminated. Run `bash run.sh`
in the archive to reproduce the enumeration.
