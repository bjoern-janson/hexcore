# Material depletion alone does not guarantee fairness against replenishment

At each cap one through four, selecting the largest local queued amount and actually consuming a unit produces a starvation lasso under arbitrary refill, just like choosing a static favorite. The dominant branch can receive a new unit before the next selection and restore the same physical tie or lead. That cyclic selection includes actual work; it is not merely stuttering. If no further refill occurs, at most the initial capacity's worth of competing visits can run before a continuously ready other branch is served.

A refractory gate that prevents the last visited branch from refilling until an opposite action removes the lasso, but its worst bound is still the capacity, not the cyclic route's one intervening visit. The strict gate can also leave the sole active supplier unable to refill after emptying its store. Allowing refill when the other branch has no pending stock preserves that utilization while explicitly requiring another local availability input. Both refractory modes thus use physical ordering state or an observation rather than eliminating them.

This audit models complete courier visits abstractly as one conserved unit of local pending work removed. It does not infer a wall-clock fairness guarantee, add a new real pressure valve, or prove that every depletion law is impossible. The raw report certifies exact finite lassos or exhaustive visit bounds. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `0e4694b2c756c690b5c120e78869540675722e390d400162bf542d78d18a8de2`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
