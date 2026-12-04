# A one-sided line orders custody; it does not make the far unit cheap

With all requests on the same side of all three sites, the
farthest currently affordable site ties exact feasibility.
When all three units are used, it also ties the total cost
in all 10,959 feasible fixtures. The closest feasible rule
misses 5,680 of those fixtures. The proof is geometric:
source distances to any target on that side are ordered
the same, and when all units are assigned the sum of
target coordinates minus source coordinates is fixed.

With spare units, the fixed order costs more in 2,430 of
3,446 one-sided feasible fixtures. When roles instead
interleave with storage sites, it misses 96,546 of 369,518
all-stock feasible fixtures. Neither real movement nor
option tradeoff disappears if requests cease to share the
geometry. A fixed traversal can encode the order where
the order really exists, not invent it everywhere.

Run `bash run.sh` inside the bundle to verify the finite enumeration.
