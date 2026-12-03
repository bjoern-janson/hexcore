# A filled carrier joint is not automatically a named joint

The anonymous n+1-body shift fills all physical contacts, but if tags stay attached it gives the wrong old tag at every cut and the wrong new tag at the receiving end. With one tag slot per site and strict continuity of each old session, a new conserved tag cannot pass along the same path. It needs one independently usable transient tag slot at every cut, taking n+1 genuine edge steps, or an added bypass. Pre-positioning the new tag avoids that transit by explicitly placing the correct identity downstream before the task. These are storage, topology and timing substitutions, not spontaneous naming.

If old named continuity is relaxed between two sampled endpoints, adjacent swaps and steps can restore all old names and deliver the new one. The minimum moved-tag cost is 3n+1: the new tag traverses n+1 edges; it must occupy every cut, so each unique old tag leaves and returns at a cost of at least two more edges. The replay's constructive swap-and-restore path attains this bound. This hides interrupted named service even if all old carrier slots remain occupied.

Finite exact search checks strict slot subsets through n=8 and the relaxed motion optimum through n=5; constructive traces through n=12 and the counting argument extend the scope without claiming new behavior for arbitrary topology. A silent swap of tasks at unchanged stations still needs a distinguishing input, as in 275. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `3f479416c12ef87c0b888469a7e2da2979daddd3b8b6ee9ab46f09c5937ac40b`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
