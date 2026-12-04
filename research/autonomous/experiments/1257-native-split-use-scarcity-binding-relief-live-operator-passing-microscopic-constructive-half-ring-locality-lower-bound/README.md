# The exact best local move can depend on material almost half a ring away

For every n=4k or 4k+2, k>=2, the same full knowledge
of current demand and the same view to radius 2k-3
can hide stock layouts that require opposite movement.
The ordinary best remaining correction decreases from
k to k-1 in one world, and increases from k to k+1
in the other. The difference is real conserved mass,
not a changed request or decision objective.

[Constructive proof](THEORY.md) supplies physical moves
plus distinct-donor lower bounds, independently checked
across 510 cases from 8 to 1,026 sites. A fixed local
rule cannot match exact shortest correction uniformly
on these assumptions without a genuinely larger view
or an earlier observation. It can still approximate,
wait, or solve a different task. Run `bash run.sh`.
