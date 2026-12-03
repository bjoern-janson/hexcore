# A fixed no-return rule can be arbitrarily wrong for the same unlabelled geometry

From a central hub with one short arm and q long arms, let the short tip be the hidden actual receiver. Until the deadline, pad each long arm beyond all available moves. Hard inlet exclusion then gets only its initial 1/(q+1) chance: a wrong arm cannot be reversed. Uniform motion can return early and retry. For each q its short-receipt chance can be made arbitrarily close to one by increasing the budget and padding the arms accordingly. Proof: every uninformed symmetric excursion on an unbounded line returns to the hub almost surely (finite gambler's ruin, then let the outer boundary go to infinity), and each returned visit has the same positive chance to take the true short arm. Taking q large then makes the hard-rule disadvantage approach one. At q=16, budget 128 in the finite run, the exact success probabilities are approximately 0.059 hard, 0.383 uniform and 0.313 soft.

On the same scaffold, if a particular long tip is the true receiver and the budget exactly equals its length L, timely service requires the unique direct walk. Hard inlet exclusion gives 1/(q+1), while uniform adds a factor 2^(-(L-1)); soft is in between. Allowing an early physical return can partly recover near-goal capability but sacrifices far straight-line probability. The productive terminal identity (not the branch adjacency) determines which loss is acceptable. No immediate transition policy comparing these arms sees that target before a real receipt.

This is a finite rational check of the parametric family plus the included proof sketch, not a universal prior or claim that all local heuristics fail. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `f11750c450652e52dfe830015d653bec1f8a00ddbae63fa4e6e952aa815fabaa`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
