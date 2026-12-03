# Local routing cut: exact assay results

Giving a token the incoming port and one extra mobile bit did not reproduce general graph exploration under the frozen relative-port controller family. No zero-mode-memory rule passed even the four training shapes. 20 of 2,304 single-bit rules passed every training instance, but none passed all five held-out shapes (indeed, no rule in this one-bit family passed all five, even ignoring training). “Held-out” means the declared shapes played no role in picking the rule, not random representative graphs. Both initial modes, all directed starts and all degree-three cyclic orientations were included.

| Held-out graph | Selected training rule: traversals failing to see every vertex / total | Standard rotor: worst target hitting | Rotor phase bits | Oracle worst distance |
|---|---:|---:|---:|---:|
| Ring with two spurs | 88/96 | 22 | 6 | 4 |
| Dumbbell | 0/112 | 21 | 8 | 3 |
| Theta | 48/96 | 10 | 7 | 2 |
| Chord and spur | 24/224 | 25 | 8 | 3 |
| Forked tree | 96/96 | 24 | 5 | 4 |

For the frozen training set the selected rule's worst hitting time was 9 traversals; its shorter paths are not a win over rotor on tasks it never completes. The untrained contour follows every declared tree, but some oriented starts on a ring with a spur never see its leaf. Standard rotor saw every vertex in every tested initial phase and embedding; oracle knows the entire graph and target and is a lower bound, not a local comparator. Rotor state widths are sums of per-site fixed-width encodings and exclude fixed cyclic port order; one mobile bit excludes the common incoming-port information and synthesized rule table. No metric implies a bound on all possible one-bit agents (e.g. absolute port numbers or a public clock, code not restricted to degree/relative order). No unlabeled topology statistics justify broad extrapolation.

Primary context: Jeff Erickson on rotation systems https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/09-planar-graphs.html ; Dereniowski et al. on rotor-Router https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2014.263 .
Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp replay.json results.json. The raw file provides per-rule coverage, hitting time histogram, and first repeating-trace witness per shape.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `85924c04166f6d57b93bd79748eaa620e0fd0f4dbd1c50dfad2362ab3ec54937`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
