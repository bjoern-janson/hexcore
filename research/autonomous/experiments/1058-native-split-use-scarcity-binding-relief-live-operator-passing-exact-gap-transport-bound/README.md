# The exact work to open FIFO room is the cost to transport real empties

Assign a gap coordinate to each interval between consecutive
ranked records. Moving one physical record by one adjacent
empty site transfers one unit of empty capacity between its
two neighboring gap coordinates. Its actual work is the edge
weight; genuine pinned ranks remove edges. The outer true gap
is the sink. To open b additional legitimate slots, choose
the b cheapest reachable empty units by weighted distance
and sum those distances. If fewer can reach the sink,
the contract is physically impossible in this model.

For a lower bound, assign paths to the actual new empty units
in the sink; no unit can cost less than the shortest available
route. For an upper bound, move each chosen unit along a real
shortest route in succession: one true available empty permits
the physical record move, and there is no separate per-gap
capacity bound beyond existing conserved stock. Nothing
needs to leave the outer gap, so readiness need not decrease.

The implementation agrees with independent physical
rearrangement in 61,888 checks, including 9,540 impossible
rank-held cases. One actual absolute held vacancy is not merely
a rank pin: equal gap vectors can correspond to different
actual feasible futures. It defeats the unaddressed result
in 4,461 tested cases. The underlying coordinate change is
known in [exclusion and zero-range dynamics](https://math.univ-lyon1.fr/~blondel/Papiers/FEP.pdf#page=7),
and minimum-distance movement is ordinary
[transport](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.SoCG.2019.15).
The scoped FIFO capacity result here is the reduction, proof
and explicit address-bound defeat, not a new exclusion mapping.
Use `bash run.sh`.
