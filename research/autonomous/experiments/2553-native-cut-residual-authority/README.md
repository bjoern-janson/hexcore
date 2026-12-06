# 2553 · The capacity left in a cut can be priced before the trip

With one body on a fixed graph, each real crossing flips that one directional gate. For a proper nonempty set X, the number of actual outgoing gates after any travel is its initial count plus one if the body is now inside X, minus one if the root was inside. Moving within one side has no effect; crossing adds or subtracts one and all the changes telescope. Therefore correct movement does not consume an unknown amount of authority across a cut; the actual current side determines the difference.

In a graph with no undirected bridges, robust rerouting after any single physical deletion at any reachable stopping site is equivalent to:
- Initially two real outgoing gates on every root-containing cut.
- Initially at least one outgoing gate on every cut excluding the root.

Proof: at any body position every cut containing that body needs two outgoing edges to survive one deletion. The formula gives those two requirements, and necessity follows because every destination can actually be reached before the edit. For a root-containing cut, use the initial occupied root; for another cut, move to any real site inside. This is a dynamic result only for this one-body pass-and-flip law. The initial condition is exactly ordinary rooted (2,1) edge connectivity (two outward root paths and one return), with standard static feasibility described by [Frank's orientation results](https://doi.org/10.1016/0095-8956(80)90071-4) and [Singh–Végh, Theorem 2.2](https://personal.lse.ac.uk/VEGHL/papers/singh-vegh.pdf).

The ordinary outward BFS initialization is inherently insufficient: the first actual trip makes exactly one gate point back into the root. Delete that gate and the undirected graph stays connected but the body has no physical entrance to the root. Across 264 labeled connected no-bridge graphs through five nodes, only 11 admit this robust scope and 188 initial orientations pass. The smallest has five sites and nine edges. Even the three-edge-connected K4 is not enough: two entering each nonroot plus one entering root would need seven oriented edges, but it contains six. One actual extra route option cannot be credited by undirected connectivity alone.

No guarantee about detour length, changing topology repeatedly, other bodies or bilateral installations is inferred. Run `sh replay.sh` (Python standard library, sha256sum). Independent reversible-component search explicitly removes edges from actual reachable states.
