# A neutral move opens a route, but even a fair clock can miss it forever

A missing slot can move through singly occupied sites without changing the number of holes. If every connected component has at least as many actual units as sites, choose a closest hole/surplus pair. All interior sites of that shortest path have exactly one unit, or a closer pair would exist. Shift the hole through those sites, then fill it with the surplus. Repeating constructs a full floor. With fewer units than sites in any component the sum cannot change enough; an actual cut can make a formerly repairable state impossible. Exact reachability on 10,812 finite states matched this criterion. Independent uniformly sampled contacts reach the floor almost surely on a finite fixed graph, because each incomplete state has a bounded-length physically permitted successful sequence with positive probability.

Ordinary edge fairness is weaker. From [2,1,0], the fixed repeating word 0→1, 1→0, 1→2, 2→1 tries every directed edge, but the only enabled final transfer is always attempted before the hole reaches its useful position. It cycles forever. Among all fixed periodic orderings on paths of 3, 4 and 5 sites with one far hole, respectively 12/24, 540/720 and 35,280/40,320 stall. Thus a fair schedule can be genuinely active and still not construct an affordable option. The non-stalling counts are exact for the declared starts here, not a general permutation law.

For a path of L edges with one surplus at one end and a hole at the other, exact rational first-step equations give mean **L² actual transfers** but **L²(L+1) total attempted contacts** under uniform independent directed attempts. A physically supplied correct direction closes it in **L actual moves**, not because it adds material but because it removes the search over when and where to interact. This is a distinction between possible action, eventual action, affordable action and scheduling guarantee. No biological experiment or real transport time is inferred from this finite model.

Run `bash run.sh` (standard-library Python). Frozen scope, exact rational equations, exhaustive state-space audits and decisive fair-oscillation witnesses included.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `b9fe1e29f4dc74ac2d7ce4e6c92e80056ad61d534541567b61ef205f86f5ee00`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
