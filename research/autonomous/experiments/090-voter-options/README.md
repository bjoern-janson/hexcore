# Passive memory in an eight-site voter medium: the coupling failed

Eight identical binary sites copy a neighbor at random under two time-varying input boundaries. No selection policy, hidden relevance score, or goal-directed update is installed. We compare unmodified nearest-neighbor mixing against a single central cut, fixed directed copying from each side, passive no memory and a conventional clocked four-bit FIFO. Every local medium gets the same eight bits and primitive event budget. The computational decoder sees either the whole word for free or one site (separate reported condition); the FIFO gets explicit write-phase signals and is not presumed to have equal physical cost.

The threshold set before coding failed. In the novel environment (old pair → independent new pair → zero), coupled copying never beat both matched local comparators at retaining old parity. Exact TV of old parity, where 0 is no usable signal and 1 is certainty:

| After final presentation, extra events | Mixed | Center cut | Directed |
|---:|---:|---:|---:|
| 0 | .008961 | .024933 | .000563 |
| 8 | .006722 | .022506 | .000110 |
| 24 | .003737 | .018009 | .000003 |
| 64 | .000840 | .009928 | below .000001 |

Directed copying is a strong stable tracker (TV .999995 at zero drift) but overwrites much sooner. Mixing offers a compromise between rapid delivery and preservation but was dominated by a much simpler physical cut for the predeclared novel task. After 64 extra events of a stable exposure, the cut had .153530 vs .034620 mixed and .000609 directed. This is not a cache performance claim on unseen inputs or an optimal architecture characterization. The two-pair FIFO discards the original pair after two subsequent writes in novel conditions, but exactly preserves old parity when one of the last two presented pairs contains it. Drift holds zero as a boundary; it is not credited with an extra timestamped write into the FIFO. Output bits from the model are not fitted to one downstream task.

Single-site parity never rises above chance. Conditional on the arrow tape, every observed site is precisely one past input or initialization. As the tape is independent of latent bits, either parity value leaves that site's marginal unchanged. Multiple sites can retain parity evidence only by jointly retaining independent world distinctions and having them jointly evaluated. This is consistent with the classical voter-model [dual ancestry of Holley and Liggett](https://doi.org/10.1214/aop/1176996306); the particular finite negative is not a new voter theorem. No physically formed nonlinear operation or environmental acquisition of useful phase was demonstrated.

Replay: Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. counts.jsonl records all exact world-conditional state distributions; summary.json contains integer TV numerators/denominators and spatial disagreement totals. The separate audit enumerates backward arrow ancestry and independently verifies small trajectories. Test-fixture arithmetic for TV normalization was corrected before the main exact run; protocol and evidence unchanged.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `421669f4a6ef43f2bb8d4a693cdc54388f7a067fb6d8e4232414f2624e19d9dd`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
