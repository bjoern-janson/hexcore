# 158 · Knowing the exact traffic state cannot make a merge recoverable

This is a full-information reachability test with no cached certificates. The controller may choose **any** physically spacing-safe action. To count as recovered, both carrier types must be able to cross their reference site repeatedly, not merely make one move. Classification uses forward recurrent components containing both kinds of crossing, plus the configurations that can reach them. Small cases also have an independent labelled closed-walk check.

| Joined layouts | Protected configurations | Safe serial forward basin | Atomic joint forward basin | At most one reverse hop before forward service | At most two reverse hops before forward service |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 empty site required | 625 | 460 | 522 | 505 | 508 |
| 2 empty sites required | 209 | 103 | 103 | 121 | 127 |

The reverse budgets lead to the *original serial forward basin*, not into the joint-action arm. Allowing arbitrarily many recovery-only reverse hops helped no further case in this finite family. Perfect serial forward control loses 185 configurations with strictly positive nominal slack on **both** routes. Atomic joint motion still loses 147 of those nominally roomy configurations, and recovery-only reverse motion still loses 117. These are counts in the frozen families, not probability estimates.

## Why spare room and observation are not enough

On two five-site routes sharing the merge at 0, put one carrier on each incoming predecessor (sites 4 and 8). The layout is protected and both loops have spare space. Moving either carrier alone occupies 0 within the other carrier's required clear headway. Moving both atomically wants the same destination. There is no forward action, whether or not a controller measures everything. One allowed backwards hop clears the one-vacancy case; two are necessary in the two-vacancy case to get into a normal forward-only service basin. This is a true change in reachable actions rather than a better estimate.

The disjoint-cycle comparator uses extra physical cells and has zero serial-forward losses among strictly roomy configurations. At exact density, synchronization can matter even for disjoint loops: atomic motion serves the extra 20 and 90 non-roomy states at headways one and two, respectively. Do not equate any finite control-path existence with fair asynchronous liveness, unchanged transport throughput, or a mechanism that learns its route. Choosing and applying the supporting actions is supplied by the oracle comparator, and partial sensing cannot exceed its feasible basin.

Run `bash run.sh`. Exact state-level reverse costs and positive and negative witnesses are in `results.json`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `31c6430e890d811da5bd705b89887db8ae8e575c329184e3dcdbb344ad5d5638`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
