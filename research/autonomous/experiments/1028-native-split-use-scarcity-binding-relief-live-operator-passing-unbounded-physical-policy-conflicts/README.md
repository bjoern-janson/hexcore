# Unbounded higher-order conflicts in a physical delivery star

**Exact claim.** Place one real parcel at the hub of a star.
Exactly one of (p) admissible outlets is live. It is
indistinguishable from the others until a handling attempt.
Pay one tick each for pickup, one edge traversal, and one
handling attempt. The minimum guaranteed completion time
is exactly (3p) ticks.

**Lower bound.** Before acceptance, every attempted delivery
reports the same genuine negative result. On that common
prefix choose the last candidate the policy attempts as the
actual outlet. Any policy that never attempts that outlet
fails there. Reaching the first leaf costs one edge traversal;
between distinct leaves two are mandatory. Each tested leaf
needs its own paid handling, and actual initial pickup costs
one tick: (1+1+2(p-1)+p=3p). Repeated visits cannot improve
the lower bound. For a finite set of worlds any randomized
policy guaranteeing the deadline with probability one in
each world has a common seed that succeeds on all worlds, so
the same guarantee bound applies.

**Upper bound.** Pick up the parcel, then traverse any fixed
order of the actual candidates, retaining it after a failed
attempt. Deliver on the first true live contact. Thus for
any (k≥2), the (k)-world set fails at deadline (3(k-1))
while each proper subset succeeds. There is no universal
small arity for such bounded-in-instance policies when the
physical capacity and deadline scale. This is a lower bound
on a guarantee, not expected runtime or a prediction claim.

The sealed exact recurrence checks sizes 2 through 10. Separate
controls make a previously supplied capability visible:
known destination needs three ticks; starting already loaded
saves pickup; a truthful arrival signal saves the unsuccessful
handling ticks; real ring links shorten physical moves; a true
coarse hub contact genuinely reveals part of the task. This
construction assumes no ability to alter the live outlet and
no such additional side information. `bash run.sh` replays.
