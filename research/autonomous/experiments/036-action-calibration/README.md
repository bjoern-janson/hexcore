# Action calibration: exact results
Cost is shown as applications/readings paired per diagnostic step. A separate initial read (symbol 0) is common to all arms. Dash = impossible for a universal guarantee. Behavioral goal means predicting the complete reachable law from the initial observed symbol, not physical identity.

| Controls | physical labeling | current physical state | behavioral model |
|---|---:|---:|---:|
| binary idle or flip | – | – | 0 |
| binary flip + known reset | 1 | 1 | 1 |
| 3-cycle | – | – | 1 |
| three states, lone swap | – | – | 1 |
| three states, overlapping swaps | 2 | 2 | 2 |
| 4-cycle | – | – | 2 |
| 4-cycle + adjacent swap | 4 | 3 | 4 |
| four states, path swaps | 4 | 2 | 4 |

For the nine frozen arms no contingent tree improves the optimal fixed word in worst-case steps. This is a finite negative, not a general theorem. In the four-state path, the particular physical current state can be certified in half as many moves as learning all labels. In the pure cycle, without physical orientation there is still an exact behavioral model after 1 or 2 moves. Direction is supplied. For identical conjugates, p'=p c where c commutes with every A; with one initial orbit only accessible rows count. In cyclic arms all rotations commute; no policy of observable histories can discriminate those paired worlds. The two overlapping swaps have unique fixed-point patterns and a common moved point, eliminating the gauge. No externally prepared blank is used, but the maps' physical semantics are handed to the decision procedure. This cannot establish emergence of a calibration signal.

Known frame: A. Seress, *Permutation Group Algorithms*, §6.1 (centralizers); Kovács and Praeger, https://archives.maths.anu.edu.au/people/Kovacs/K060.pdf (semiregularity of centralizers on transitive domains). No novelty claimed against established discrete identification methods.

Run Python 3.12 stdlib: sha256sum -c SOURCE.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp replay.json results.json. Result includes full optimal trees and shortest feasible fixed words. Infinite answers follow finite graph exhaustion. Tests compare all initial-world pairs with distinct direct product traversal and replay every selected tree in physical coordinates.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `51b746cff7445f13c5db556a91458c8d3bf74ea0b0a82ee81c5e5767bf562e22`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
