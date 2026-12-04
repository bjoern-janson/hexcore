# 941 · One vacancy uses paths and real windings, not connectedness alone

For fixed positive symmetric edge costs and one vacancy, deleting
backtracks preserves the actual trace's effect while lowering cost.
A tree leaves one walk per final hole; on one cycle every reduced walk
is represented by a rooted winding followed by the path to the exit.
A full cycle rotates the other cycle occupants, so the cheapest class
is among the nearest positive/negative windings modulo L−1. This is
a bounded-cost application of [Wilson's graph-puzzle framework](https://doi.org/10.1016/0095-8956(74)90098-7),
not a claim to have discovered the underlying homotopy argument.

The local factor matched full Dijkstra on 33,128 exact placements
across the tree/unicycle fixtures and both clocks. Simple-path-only
missed 7,650 distinct reachable placements per clock in the five-site
unicyclic family. On the minimal six-edge witness, holding outlet 2 or
3 leaves graph inventory compatible and the vacancy component intact,
but destroys the winding that makes BBB constructible in seven slides.
The one-generator approximation misses 120 of 216 distinct placements
in the two-cycle foil per clock; the one-vacancy argument also fails
with actual second holes. No claim of learnt topology or local policy.
