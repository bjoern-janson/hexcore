# Neutral route drift: exact results
The same current function can sit at a different distance from a future one. Keeping rewires that leave the current endpoint map unchanged does not predict which new operation will be wanted. Its useful effect here was mainly **after** the new need appears: some routes initially need a neutral step to reach the new goal. Taking same-function steps is ordinary neutral mutation; no new learning rule is claimed.

| Graph | Goal ever reachable, direct gain only | With neutral steps | Goal reached in 16 tries, direct only | With neutral steps |
|---|---:|---:|---:|---:|
| Theta (2,232 start/label/goals) | 16.13% | 32.26% | 14.57% | 22.58% |
| Figure eight (3,816) | 8.81% | 32.70% | 7.57% | 12.60% |

By contrast, 16 neutral exploratory tries **before** the shift improved subsequent 16-try strict success only from 14.57% to 15.65% (theta) and 7.57% to 7.84% (figure eight). At a one-try deadline the figure eight became slightly worse (1.13% to 1.08%). Blind prior drift got better aggregate success but silently changed the current map in 4.90% or 2.13% of cases respectively, and so is not a correct replacement. Even the oracle over all compatible mergers had no goal-reach path in most declared opportunities, including edge-map assignments admitting no useful function. No worst-start guarantee is claimed.

Each finite-horizon probability is exact: numerator in JSON divided by `number_of_cases * offer_degree ** total_trials`, or by its corresponding single-budget exponent for pre-only disruption and post-only curves. A full-lap probe distinguishes identity and the two 3-cycles using input 0 under the declared A3 promise; one probe per trial in the conservative cost ledger, plus the same structural attempt budget for all. Readback cost is ten edge steps in theta, twelve on the figure eight, per lap (so 160 or 192 for sixteen probes), on top of the cost of each perturbation, timeout and rollback. Blind does not use this probe; strict prepare can simply refuse mutations. No wall-clock speed advantage or longer-run semantic robustness was shown. Neutrality here is external full-tour behavior, not an internally detectable fact with zero travel cost. No live operating continuity is assumed during individual exploratory splits.

Test correction: an initial toy test had a forward direction expectation for a backward dynamic programming recurrence; it was corrected before the outcome data run. Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp replay.json results.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `bf062aacd37c8ab9a8f78f3f88aa33b9db9c98e0e768ef23e113613930b25b1f`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
