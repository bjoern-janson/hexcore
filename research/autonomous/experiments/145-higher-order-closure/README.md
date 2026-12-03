# A k-way deadlock invisible to every proper-subset test

Prepare k live guarded five-rings in the indicated phases. Proposed contacts form a ring at the component level. The incoming-to-outgoing path in each component has length 1 or 2; choose the number of length-2 paths so the mixed circuit length is divisible by three. Increase phase by one along that whole proposed circuit, filling each remaining local phase word to retain winding +1. This is a fixed constructive witness, not random evidence that the components would choose those endpoints spontaneously.

Every **proper subset** of new contacts yields a forest after contraction, so every retained graph cycle is an original non-saturated five-cycle. The original modes keep progressing under site-fair attempts; the selected nodes do not all freeze. If all k contacts close from the **same current snapshot**, the new mixed circuit consists entirely of blocking predecessor edges. Its vertices never advance. On the connected graph all other advances are bounded by twice their distances from a blocked vertex (bounded edge-count difference along paths), so repeated fair offers eventually freeze them too. All original winding signs survive. Exhaustive replays at k=3,...,8 verified all 498 proper masks kept advancing over the fixed horizon, and full closures reached a freeze after only two or four other advances, depending on k. This information about topology and phase does not come from any staleness or pulse-count confound.

Thus even checking all pairs, triples, or every proper subset is not a general composition guarantee: for any finite fixed order choose k bigger. At the same time a forest-only rule is conservative: rotate the phase of a single ring and at least one connector has equal endpoints, so every newly closed mixed cycle remains unsaturated; the same full topology is now safe. Joint cycle/phase analysis is a stronger conventional oracle. Coherent equality discipline can avoid saturating newly formed paths where its eligibility holds; a selected treelike architecture avoids the global cycle test by restricting the set of allowable simultaneous changes.

This is a graph/invariant result for the declared guarded model, not a claim that arbitrary evolving networks obey it or that a cycle-aware transaction is new. It marks a structural stop point: adding more independent local checks of a fixed bounded order cannot fix arbitrary composition. The open design question is how to obtain physical compartments or an owned coordination boundary without hiding their resources.

Run bash run.sh. Python 3 standard library.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `dbdce2cc64f5bd2bdd696df6773739a7ed27dd76acb3e1a8b2c2e77933f7815e`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
