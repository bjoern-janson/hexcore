# A donor loop can make the pulses, but it does not transmit its direction

Two guarded five-cycles with one effective contact. A booted circulating mode produces an internal phase signal. At contact, B's resting site can accept a pulse when A's contact cell is excited. This is supplied physical coupling, not a timer or coordinator. There is no scheduled excitation after starting A in the coupled arms. The side-conditioned receptor rate field and model-defined direction remain externally supplied.

Under stable near-rate tilt, at 128 calls, the coupled donor writes the desired B orientation with probability .12050; with reciprocal feedback cut this is .04303. The physically disconnected periodic and independent open-contact controls give .14913 and .15368, respectively. Their realized effective pulses average 1.2827 and 1.2940, versus 1.2605 coupled and 1.0264 with feedback cut. Mean pulse counts are close in some comparisons, but actual exposure is not matched; no timing-efficiency or intrinsic advantage is inferred. The guarded-only contact gives B motion without changing zero winding, as expected.

After near-field reversal, desired-direction mass at 128 is .10579 coupled, .10648 periodic, and .14283 independent. Coupled has less residual old direction than periodic (.01360 vs .05464); it doesn't write more of the desired direction. The held-out far reversal defeats all five arms, dominated by old/wrong or zero direction. Thus internal timing can produce a delayed write in B, but is not a robust adaptation improvement. The positive stable probability should not be confused with clock-free learning of the objective or rate profile.

**One contact can carry timing without carrying handedness.** Reflect A around its contact while leaving B and its physical rate field untouched. Uniform A clocks preserve the law under this transformation, even with reciprocal B feedback, and A's rotation sign flips. Thus every B observation has exactly the same law under reversed donor direction for the one-contact setup. Moreover with uniformly driven B, B's own reflection pins the B contact and forces equal observed sign probabilities. Neither limitation is because the donor failed to circulate. This is a geometric information cut, not an exercise in decoding capacity.

Replay in Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. All 20 contexts checked with exact integer values, mirrored countercondition and active-no-memory control; partial.json is a rerun checkpoint after each arm, not an input.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `40efa0e12832e0844f334aa3c86b0e02704e46bab49ff98e1965c4ba1fd4e2bf`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
