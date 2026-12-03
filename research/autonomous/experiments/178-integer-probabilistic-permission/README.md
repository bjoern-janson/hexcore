# 178 · Waiting buys low expected risk under IID visits, not permission under matched marginals

The tested recipients are all in the 810 history/family exposures whose source is guaranteed ultimately quiet. Connect one prepaid unit after (D) complete sweeps. Under independent uniform random sweep orders, compute the exact probability that any later exchange wrongly releases it. Writing states are not assigned a convenient prior: each result takes the worst among all compatible post-writing states.

| Sweeps waited | Worst risk of eventual false delivery |
| ---: | ---: |
| 0 | 1 |
| 1 | 1 |
| 2 | 5/12 |
| 4 | 5/48 |
| 8 | 5/768 (about 0.65%) |
| 16 | 5/196608 |
| 32 | 5/12884901888 |

All 810 are below 1% at eight sweeps; none of those finite waits certifies the whole set at zero risk. At 32 sweeps, 506 histories retain some nonzero risk. Exact first-event equations, not sampled tail counts, underlie the table.

The six-right-pulse control shows why independence does work here. The trapped states ((1,2,3)), ((2,1,3)) alternate under one favorable sweep ordering, with a quiet escape available at each stage. The IID risk from the first state is (2^{-D}) for even (D), and (2^{-(D+1)}) for odd (D). But a fair eventual continuation can be preceded by either of two precommitted alternating schedules, chosen by a single random phase. Every sweep through the observation horizon then has the same uniform marginal, yet after any positive wait one branch keeps emitting and the other is already quiet: **false-release risk is (1/2)**. Both branches eventually take a quiet escape. A uniform-looking schedule is not evidence that the risks multiply independently.

No calibrated physical scheduler or deterministic safety assurance is implied. A physically certified guard remains a different mechanism, with the fidelity tradeoff seen in study 177. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `670f9f30b593d38f68cf60f52820308b43c1e76d636ac17ea6ad0c5021aa35c3`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
