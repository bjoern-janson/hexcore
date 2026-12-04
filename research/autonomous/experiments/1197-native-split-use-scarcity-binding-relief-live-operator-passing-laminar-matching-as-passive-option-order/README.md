# A fixed order suffices exactly on every subinventory when access scopes are laminar

Suppose resources can each serve a set of roles, a unit is
used once, and there is no difference in action cost or access
time. If every pair of scopes is either disjoint or nested,
all resources compatible with the current request are nested.
Take the least inclusive available unit. In any valid offline
assignment using a larger unit now, the smaller unit is either
unused or used for a later request. Use the smaller unit now
and, if needed, swap the larger unit to that later request,
which it can also serve. Repeat after each real arrival.

Conversely, an overlap with exclusive roles on both sides gives
a failing two-unit subinventory: serve the shared request, then
the role exclusive to whichever unit the controller just spent.
Each future separately has an offline solution. No single causal
policy can guarantee both. This necessity is for all permitted
subinventories, not for every larger inventory.

On 19,656 laminar pairs of inventories and sequences, both
least-first and ordinary ascending mask order reached the exact
8,862 feasible cases; reversed order lost 2,862. A binary
ascending mask already orders proper subsets before supersets,
so enumerating flexibility at run time is avoidable in this
setting. On crossing inventories least-first lost 695 of 6,402
offline-feasible fixtures. All crossing-pair foils replay.

This is a scoped exchange argument for the established matching
problem, not a new general matching theorem. The known scopes and
instantaneous access are the supplied structure. See [references](REFERENCES.md)
and [frozen protocol](PROTOCOL.md). Run `bash run.sh` in the archive.
