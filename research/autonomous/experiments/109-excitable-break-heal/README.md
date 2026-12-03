# An open contact is enough; no alternate cycle or phase pulse is necessary

A five-site receiver starts in a zero-winding phase pattern carrying some transient donor direction evidence. We temporarily remove one original edge other than the fixed 0→1 orientation anchor, let ordinary random single-site guarded updates occur on the resulting path, then restore the exact same edge. An absent edge is not a hidden boundary pin. We never force or label a phase.

All four allowed single edges have a positive restorative-write outcome at the declared nonzero waits. Example: phase word (0,1,0,0,2), open edge (0,4), allow the normal excitation at site 0 (previously obstructed by the phase-2 neighbor), reclose. The old cycle now has winding +1. There was no alternate cycle while the edge was open. At the early t32 source snapshot and 16 calls the best fixed single contact writes the desired sign on .08688; a calibrated choice can reach .13557 and the source-informed choice .21422. The previous calibrated two-edge swap-and-restore achieved .11846 at that setting, but wins over single contact at the t64 and t128 fixed settings; no general hardware comparison follows. Heating with one geometry and judging another are genuine actuations even without a phase pulse.

The intact-cycle chord control yields zero stored direction for every input and wait. A guarded update cannot wrap the phase difference across any existing edge, so if the whole original cycle is present its invariant remains, regardless of extra neighbors. Opening an edge removes a constraint; closing at the changed endpoint relationship makes the written phase durable. Healing immediately also returns exactly zero.

Staged swaps expose why “atomic” is a resource. For the lex-first 2-opt, we tried all 24 ingress orders with reverse restoration, one ordinary call between toggles and eight in the alternate graph, total 14. At the t32 snapshot, success ranges .07712 to .10070 versus .08757 for atomic switch with 14 alternate calls, or .07241 for the time-aligned atomic control with only eight alternate calls. At t128 the staged range is .05491–.06543 versus .06447 atomic. Neither “jitter harmless” nor “batch always improves” follows. The intermediate physical graph changes the action, not merely its duration.

No physical contact controller, physically learned switch location or autonomously chosen hold duration is provided. No signed pulse is used; none of these fixed writes is reliable on every run. Exact conditional state distributions from the previous verified assay are unchanged.

Replay in Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. All 24 staged orders and four physical single-contact witnesses in summary.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `024fab349b5c6c88b11e0c8f0565d602d9bd242348d3bc5316ab63d55e44f0a5`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
