# A fixed physical tour is exact even under limited moving demand

Across 2–7 outlets, a real round tour matches the exact
no-announcement minimax clock for zero, one, and two
changes, whether authorized immediately before handling or
immediately after a true failure. Example at seven outlets:
21 ticks with a fixed role, 39 with one switch, 57 with two.
An initially correct announcement still takes 21 under one
before-handling switch, but only three if a switch is allowed
only after a failure. A real true closure at every failed
outlet returns the deadline to 21 under either timing law,
even if role switches are otherwise unrestricted.

Without that closure, unrestricted motion can forever keep
the live role elsewhere along the common negative trace (at
least two outlets). The closure is a persistent exclusion on
actual moves, requiring as many as one physically held state
per failed outlet. It does not infer demand. Verified equality
with the fixed tour is a result for these exact finite sizes,
and not a general formula asserted for all move graphs.
Run `bash run.sh` for raw evidence and paid witnesses.
