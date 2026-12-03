# Reusable avalanche threshold bound
In a fixed dissipative abelian medium, repeating an additive query cannot yield two different permanently reusable answers from a fixed threshold on linear sink loss. A one-off answer can clearly depend on the starting state; what fails is reuse without refreshing the stored context.

Proof: on a length-L phase orbit of repetitions of a fixed additive query vector q, the stored state returns exactly to its start. The aggregate toppling counts u obey the balance equation Δu=Lq for the nonsingular reduced toppling matrix Δ. Thus u/L, the average amount emitted at each sink, and any fixed linear observable of those amounts have a context-independent cycle mean. If two phase orbits had opposite constant threshold answers, one mean would have to be at least the threshold and the other strictly below it. Therefore a truth-table entry may differ sporadically, but not persistently across two stored contexts when that entry can itself be repeated indefinitely.

Exact directed-state enumeration of four small undirected-with-sinks graphs checked 252 periodic orbits across 70 specified queries and 340 varying thresholds. Zero contradictions. 182 graph/query/measure combinations have one-off variation, so the negative is about repeatability, not absence of computation. Concrete example: a fixed one-grain query on the diamond alternates sink losses 0 and 2, despite identical long-run observed mean across contexts. Existing Abelian sandpile algebra supplies the balance law; no claim of novelty or priority for this corollary.

The scope is important: finite graphs, fixed dynamics and additive queries, fixed threshold on linear total output, and indefinite reuse. A short guaranteed horizon, changes to input encoding, restoring/resetting state, parity or nonlinear coincident outcomes, reading a nondestructively visible invariant, or non-abelian dynamics are not covered. The point is to eliminate a tempting output interface before optimizing a controller around it. Source: Deepak Dhar, https://doi.org/10.1103/PhysRevLett.64.1613 .
Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `a02e908c938b40aca2911a43369ea7bfc248edcc0457fe060bb156b41fae1f6f`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
