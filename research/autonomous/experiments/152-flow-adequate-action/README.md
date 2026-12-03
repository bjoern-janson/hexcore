# 152 · Adequate action is not winner identification

In this 448-world finite assay the usual winner-ranking endpoint both demands information an adequate action may not need and can overlook information a deadline actually requires.

At a one-unit deadline and threshold 1.5, sign-only observation guarantees delivery in 168 worlds; 120 of those do not identify the larger steady gain. For example, from legacy gains (1,3), gains (1.5,3) and (3.5,3), both at rates (1,1), yield the same signs (+,0) and opposite rankings. The unchanged second valve guarantees 1.5 across the entire sign class. This substitutes a physically supplied conservative service floor for winner identification, not for sensing or physical access in general.

At threshold 2, two exact samples identify the larger steady gain in all 448 worlds but certify delivery in only 182 of the 204 physically feasible worlds without an added promise. The same constant measured level 3 hides rate 1 or 2 on the unchanged branch; from a separately resting production valve its service can therefore be 1.5 or 2.25. Two exact samples certify all 204 feasible worlds if feasibility is promised; they do not have this guarantee from the traces alone. A rank-and-act baseline also fails for a different reason: with gains (3,3.5) and rates (2,1), the smaller-gain valve alone meets threshold 2 by the deadline.

The oracle enumerates per-world feasible actions, the conservative comparator intersects each class's adequate action sets, and the forced uniform comparator maximizes successful worlds without claiming a guarantee. Threshold, physical deadline, exact samples, known legacy gains, independent production reset, and matching sensor/action labels are imposed by the experiment. No claim about learned affordances or a physical prototype follows. Use `bash run.sh` to reproduce `results.json`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `437b4a9b1c3980a62e49411da3985f62d9b62da8534b73ec1d9d0067be11a626`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
