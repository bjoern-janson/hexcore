# 824: Exact geometry of the rewrites an outside role cannot observe

A job requests a fixed set of sites, succeeds iff all are really ready, and consumes readiness on exactly those sites. For an order-preserving, equal-stock rewrite on a finite unrestricted occupancy cell, the following are equivalent:

1. Every exposed job can execute on either side of the rewrite with identical success and identical final stocks.
2. The rewrite acts separately and conserves material within the groups of sites which occur in exactly the same exposed jobs.

**Proof.** For one offered job on a site subset S, fix any outside occupancy T. The rewrite must leave the entire job set occupied at input T∪S, and commutation when executing the job gives F(T∪S)=F(T)∪S, with F(T) disjoint from S. Monotonicity then sandwiches every intermediate F(T∪U), U⊆S, between these endpoints, so its outside projection is F(T), and stock conservation fixes the size of its inside projection to |U|. The inside projection cannot change with T: monotonicity orders it above the empty-outside projection, which has the identical size. Thus the rewrite factors across S and its complement. Apply all supplied job cuts: each output bit depends only on input bits in its common-membership group. Conversely each job is a union of whole groups. Groupwise stock conservation preserves whether those groups are full and group independence makes clearing them commute.

Exhaustive four-site check: 7,128 allowed rewrite tables crossed with all 1,024 families of singleton and paired jobs. One exposed singleton leaves 66 compatible rewrites; one compound-only pair leaves 16. Adding a separately usable member of that pair drops the count to four. A path or star of actual pair roles distinguishes every site, leaving only identity. Every compatible map for a nonempty four-site family was expressible by fixed moves/swaps that commute at each primitive, not just at the endpoint. Thus the exposed jobs can really interleave with those programs, not merely observe safe final counts.

This removes concurrency observation and history for the certified interface. It does not remove a genuine role by declaring its port invisible. A real A/B swap commutes with the joint A–B job but changes whether an A-only job can execute. The loss of that A-only operation is a real external affordance, not an internal optimization.
