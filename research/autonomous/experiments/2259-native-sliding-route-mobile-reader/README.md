# 2259 · One mobile reader can replace stations, but needs route rights

Exact continuous service here means real read access at every completed tick, and the same reader physically returns to its initial slot at the final named swap. The same six-node odd-chord model gives these matched outcomes among 30 targets:

| Actual reader arrangement | Read only when collocated | Read within one edge |
| --- | ---: | ---: |
| Fixed head | 3 | 18 |
| One movable head on independent rail | 30 | 30 |
| One movable head sharing edge capacity | 3 | 30 |

With zero read radius, following a moving old tile requires a simultaneous traversal of the same edge. An independent rail can do that; a shared unit-capacity edge cannot. Real one-edge access can replace the independent rail in this fixture. Across all targets that both mobile radius-one arrangements serve, the exact elapsed sum is 558 ticks with 51 actual reader moves at the optimal-tick tie. The separate collocated rail reaches the same elapsed sum but moves the reader twice as much (102 actual traversals). These are counts across exact planned routes, not rates from a physical deployment or proof that a future environmental route can be followed without notice.

The independent reverse product-graph solver verifies all shortest elapsed and minimum-reader-motion ties, literal edge contention and actual old availability. A mobile head substitutes for static positions only by using genuine extent and transit rights; an inferred location or shared route counted twice does not suffice.
