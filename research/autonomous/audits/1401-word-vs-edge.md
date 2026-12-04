# Follow-up audit: a held-out word need not require a learned new transition

[Study 1401](../experiments/1401-native-split-use-scarcity-binding-relief-live-operator-passing-transition-acquisition-preflight/) found a reset/toggle family whose ordinary reference clears a 95% guaranteed-recovery gate on complete words kept out of training. This does not yet justify a test of acquiring an **untraversed primitive transition**. Independently enumerate the actual moves in each training run, then stratify the already frozen tests after the fact. Nothing in the native medium was trained and no held-out labels were fed back.

| Fixed registered observation scope | All unseen complete words, safe | Requires an actual untraversed primitive step, safe |
|---|---:|---:|
| Short exposures | 1,668/1,728 (96.5%) | 276/336 (82.1%) |
| Extended exposures | 1,428/1,440 (99.2%) | 144/156 (92.3%) |

In both cases the already-seen-steps stratum has 100% safe coverage. Even if the decoder is granted the otherwise hidden fact that a request belongs to the new-edge stratum, the two safe numerators do not increase. In the extended case, a uniform-posterior guess can still hit 150/156 (96.2%); that is not a universal guarantee. The verifier emits a concrete identical-transcript witness where both four-step paths are genuinely new yet the correct absolute destination differs.

**Consequence.** Do not run these fixtures as if guaranteed new-transition acquisition could pass the frozen 95% gate. They can test new compositions of old operations, and they make the previous distinction precise. A different observation regime or independently formed family is necessary for a stronger acquisition test. This is an append-only retrospective audit, not a counted additional experiment or a change to the original result. Reproduce with `python3 research/autonomous/audits/1401-word-vs-edge.py`.
