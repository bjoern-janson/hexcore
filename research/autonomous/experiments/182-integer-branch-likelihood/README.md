# 182 · Branching can carry a statistical trace, but the tested gain is small and scheduler-dependent

One-port trees in study 181 have a common possible plateau for every word with the same pulse count. That prevents robust order recall. Under a separately supplied IID model for bond visit order, exact likelihoods can nevertheless favor one same-dose input word over another. Nine of 45 tested families have such likelihood differences.

The best IID-calibrated bit decoder improves on the exact count baseline by just **0.354 percentage points** (four families improve at all). The corresponding best pair-XOR improvement is **0.030 percentage points** (six families). Both maxima occur in the short-root five-site T with six inputs of four units; neither maximum needs arbitrary vertex names. The likelihood witness includes a plateau shared by two equal-dose histories but with different probabilities. These are exact probabilities, not confidence intervals from observed samples.

Changing only the writing schedule matters. Applying the same IID-trained decoder after fixed or reverse order sometimes makes parity prediction worse than count (two and one tested families respectively), and re-estimating the decoder under the actual fixed schedule can give a larger gain. The timed schedule is an external resource, not a feature the medium discovered. The uniform prior over historic words and later specified queries is also explicit; no prediction of which query will matter is shown.

The gated FIFO remains far stronger for general future recall. The result is a small statistical history residue, not robust constructive memory. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `f5852823cef1eb37b8fcfdfca96fdae350d7054c0a8173192d62a0e83afd45be`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
