# What is worth keeping before a change? Hexcore retention audit v1

**Verdict: do not advance the lane-hazard predictor.** On the primary eight-KiB packed budget, it consumed **63.24% more** measured lifecycle work than the best conventional policy per model/regime (best selected after the fact to form a strong comparison envelope). It consumed **18.61% more** than its exact no-hazard design comparator, root GDSF. The result was worse on all six models and under all three regimes, both budgets, and both predeclared management-cost sensitivities. These are unit-count comparisons, not wall-clock percentages.

| Policy | Lifecycle unit work at 8,192 logical bytes |
|---|---:|
| Exact recompute (no cache) | 4,965,128 |
| Lane-wide invalidation + LRU | 4,705,976 |
| Root exact dependency certificate + LRU | **4,415,472** |
| Root exact dependency certificate + GDSF | 5,651,143 |
| Subquery exact dependency certificate + GDSF | 15,944,882 |
| Root exact dependency certificate + GDSF + recent mutation hazard | 6,702,849 |

Root certificate + LRU used **11.07% less** than recomputation in aggregate at 8,192 logical bytes, but not at 2,048 or at double management price. At 8,192, it was best in nine of 18 cells; recomputation won six and coarse LRU won three. The tested subquery arm bought the lowest evaluator logic count (2,206,366), but management work (13,738,516) overwhelmed it. The hazard candidate saved only 34,405 logic units versus the certificate LRU while incurring 2,321,782 more management units. This is evidence against this additional mechanism, not against all retention policies.

**Predictive signal ≠ value.** The warm update-rate ordering correctly predicted the higher-rate stratum in all 48 stable runs and in none of the 48 reversal runs. Under independent update assignment it was right 20 times, wrong 26, with two ties. The candidate itself uses a rolling 32-update history, not the retrospective whole warm-window diagnostic. Neither test knows future observations or outcomes; the diagnostic only predicts a mutation-rate ordering, not realized usefulness of a particular record.

## Evidence and limits

- Eight unmodified upstream sample fixtures from pin 6802b4d859d2773eea72c2315b3a9f027a2893a0. All eight official OpenFGA CLI model test commands exited successfully. 342 unique upstream Boolean assertions independently agreed with the fresh evaluator and bottom-up oracle.
- 144 held-out traces (six fixture models × three regimes × eight seeds), 276,171 trace queries and **3,037,881 arm-query comparisons**, all exact against the independent algorithm in this package. Fixture replication and mutation schedules are synthetic; no production traffic, no real users, no service penetration test, no protocol exploitation. Models were known in design; seed commitment, no post-result tuning, and independently authored model semantics are distinct from blinded models or external replication.
- The full authoritative relation store remained available. Changes are toggles from supplied tuples, not entirely new schemas. Missing cached support can always be recomputed here. Observed adjacent-epoch paired checks included 2,681 flips and 32,889 unchanged outcomes; this describes repeated queried keys, not all possible checks or proof independence. Tiny mutation fixtures separately exercise direct-grant removal with a surviving owner route, removal of both, and grant-induced invalidation of a cached denial.
- The baselines are conventional strategies implemented for this finite assay, not results from an optimized production engine. This is not a DRed or differential dataflow performance comparison. Fixture ground dependencies were acyclic for the tested checks. The packed budget is a logical model, not process RSS; modeled primitive counts approximate work and omit Python implementation details such as full transient allocation, sorting comparisons inside tuple iteration and orchestration. Cache certificate union construction is not separately charged in the primary accounting. Neither work-weight sensitivity nor the small-family bootstrap supports an inference to production runtimes.
- Source and protocol hashes were checked before the evaluation. A fresh subprocess reproduced the raw per-arm CSV and its summary byte-for-byte; see REPLAY.txt. Bottom-up oracle independence is algorithmic and an official third-party CLI checks the original fixtures; no independent investigator ran the test.

## Replay

Python 3.12.16 and PyYAML 6.0.3 used. With that dependency installed, the primary replay is local and needs no server or network:

```sh
export PYTHONHASHSEED=0
sha256sum -c FREEZE.sha256
sha256sum -c SOURCE.sha256
sha256sum -c EXPLORATION-FREEZE.sha256
python -m unittest -v test_assay
python run.py --mode fixtures
python run.py --mode evaluation --workers 4 --out replay.csv
python analyze.py replay.csv replay.json
cmp RAW.csv replay.csv
cmp SUMMARY.json replay.json
python explore.py > replay-exploration.json
cmp EXPLORE.json replay-exploration.json
```

Optional external fixture calibration: use [OpenFGA CLI v0.9.0](https://github.com/openfga/cli/releases/tag/v0.9.0), verify the Linux x86-64 download hash in calibration/openfga-cli.txt, and run `fga model test --tests inputs/NAME/store.fga.yaml --verbose --suppress-summary` for all eight model directories. The official executable is not included. Fixture licenses and notices are under inputs/.

PROTOCOL.md is the unchanged prospective contract. FREEZE.sha256 commits to input bytes and held-out seeds prior to implementation; SOURCE.sha256 commits to the source before evaluation. RAW.csv is unaggregated by trace and arm. SUMMARY.json has model/regime splits, lifecycle vs scored slices, cost sensitivity, and bootstrap. THEORY.md is the decision/control synthesis. EXPLORATION.md and EXPLORE.json are the deliberately separate exhaustive one-bit retention experiment, with no main holdout reuse.
