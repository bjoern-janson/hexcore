# The signature can move from the controller to the environment

Same 2,415 pairs of balanced binary sensor laws on hidden three-bit states as Bridge Generators. Instead of steering the steps, the environment flips a random coordinate at each observed event. The decoder sees only the output word in the untagged case. It knows the rates and candidate laws, and it can distinguish successive events; no phase policy, command labels, or side channel about waiting times are supplied in that case.

| Six moves, exact | Permanently indistinguishable pairs | Perfect at this deadline | Mean total variation |
|---|---:|---:|---:|
| Symmetric untagged agitation, relative rates 1:1:1 | 611 | 0 | .3245 |
| Biased untagged agitation, rates 1:2:4 | 203 | 0 | .3830 |
| Symmetric agitation with each action tagged | 203 | 12 | .7276 |
| Biased agitation with each action tagged | 203 | 12 | .6756 |
| Fixed Gray walk, action path known | 203 | 2,212 | .9159 |

The 408 extra symmetric equivalences are exactly those added by coordinate relabeling on top of state translations in this finite domain (verified both directions). For example table masks 15 and 51 read different coordinates. Symmetric untagged motion preserves their identical laws at every horizon despite visiting all states. Known unequal rates break that symmetry without adding an action label or feedback controller. **Every pair discernible by a tagged probe had a two- or three-read word with different probability under untagged biased agitation.** This is statistical identifiability, not certainty on a two- or three-read sample. The bias is a supplied physical asymmetry, not an emergent estimator or learned intervention, and this result need not hold on larger cubes.

No untagged pair can be distinguished with zero error after any finite number of moves in this setup: every nonconstant binary law on the connected cube has a crossing edge; alternating that edge generates the same alternating output word with positive probability under both laws, possibly along different edges. For tagged random motion, if a common before/after pair exists under any one tag, repeating that same tag forces the overlapping word to persist at every finite horizon. Only the 12 already-perfect one-move pairs escape. The deterministic Gray walk removes that repeated-exploration risk but supplies a schedule. Equal moves and reads do not equate phase, action-tag memory, or hardware costs; equal weight rates help the logged mean and hurt the unlogged mean in this assay.

Exact row-basis search follows the general method for [Tzeng's probabilistic automata equivalence](https://epubs.siam.org/doi/10.1137/0221017). For each pair the 16-dimensional signed row starts with eight +1 and eight −1; advancing a symbol restricts and then multiplies by the weighted move matrix. The row sum is zero iff the word has equal probability, because the denominator is common. BFS visits descendants of basis vectors only (keeping actual words and raw rows), so a zero-total invariant row span certifies every word, not just the first few. Direct trajectory enumeration independently checks 84 finite scores, and the graph-isometry test covers all pairs. Unit tests and exact output from the frozen protocol are provided. An early debugging assertion that finite tagged TV must be strictly below 1 was removed after the exact counterexample (15,102); this was not a protocol restriction, and these exceptional complete cases were retained.

Replay from this directory using Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. all_pairs.jsonl stores every numerator/denominator, exact shortest distinguishing word or equivalence and basis rank; summary.json stores aggregated results and one permanent equivalence certificate beyond translation.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `a61759370abd0fde8b3be8df0e0c82372a1226a1bf55774d333968b36b0b7e30`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
