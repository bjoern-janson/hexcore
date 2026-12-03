# A change in the input law can reverse the memory ranking, or just break the decoder

No retuning or assay changes: same voter copy schedules and storage as Tag Query Envelope, 63 parity questions asked after capture, two port geometries and two horizons. Stable and reversing transitions have odds 7:1 within each port, period-two recurrence uses the same odds two positions back, and novel is independent fair bits. All hypotheses have positive support. Compare equal-prior conditional TV for evidence (not class prevalence), calibrated natural decision accuracy, and the same natural accuracy for the unchanged iid decoder.

Mean conditional TV at first 3+3 probe:
 
| Input law | First-source latch | Previous-source latch | Prefix XOR |
|---|---:|---:|---:|
| Independent | .1591 | .1493 | .1493 |
| Stable | .4651 | .4265 | .4101 |
| Reversing | .3824 | .2732 | .2775 |
| Period-two recurrence | .2147 | .3309 | .2937 |

This is a fixed protocol ranking reversal (not a universal average relevance metric). On 4+2 recurring, the first latch instead wins even at zero drift, .3688 vs .3564. The geometry and class of possible query tasks matter; a generic retention score does not supply their relative value.

The previous and prefix latches still satisfy the exact earlier conjugacy for **each** nonuniform law if the previous-latch prior is transformed along with the source variables and target. The study also verifies frozen-iid scores under the same conjugacy. Equal performance under the *same* changed prior does not follow; reported equivalence under iid was limited to that invariant prior. 

With a reversing drive at first 4+2 probe, for parity mask 49 (sources 1, 5 and 6) the actual target has balanced classes, and a first-latch snapshot supports **77.72%** Bayes accuracy when interpreted using the right law. The unchanged iid decoder achieves **38.33%**, below guessing; direct summation independently confirms this case. Hence some negative transfer comes from interpretation rather than erased evidence, even when class imbalance does not give a default advantage. In the 3+3 reversing case an iid-calibrated first-latch decoder falls below the actual prior-only rule on 41 of 63 questions; some of this wider count reflects prior imbalance, which is why the balanced witness is reported separately. An estimator able to adapt to a changing prior is not provided or assumed to be free.

Replay: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. All results exact numerator/denominator. For each query array [TV_numerator, TV_denominator, posterior_bayes_gain_numerator, iid_frozen_gain_numerator, common_gain_denominator]. Gain is over a prior-only decoder given the actual law. The earlier uniform reproduction and clean data input semantics are preserved. A fixture was corrected for the exact prior-only behavior of a stale tied decoder (which randomizes instead of exploiting the new majority); no protocol changed. Nothing here shows learning of a rate change by the medium itself.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `08706c0d167a30c5e845c3f0565fc1c869b930cb70f935983be5533cc8642103`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
