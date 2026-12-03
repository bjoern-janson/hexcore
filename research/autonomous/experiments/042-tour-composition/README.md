# Route composition cut: results
All edges are physically reversible: traversing the reverse direction applies the inverse group operation. The token can execute a different map without changing any edge operators or the set of directed edges used. It must change their order, and the operations must not commute.

| Graph | One-tour tables | Tables interleaving the two fundamental chords | Nonidentity S3 trials |
|---|---:|---:|---:|
| Path | 1 | 0 | 0/1 |
| Simple ring | 4 | 0 | 0/24 |
| Theta (four vertices) | 32 | 2 | 36/1,152 |
| Two triangles sharing a vertex | 54 | 2 | 36/1,944 |

The token used a binary additive transport or all permutations on three symbols. Every binary closed tour was identity: each directed edge and its inverse are present once, and commute. For two fundamental chords normalized against a fixed identity spanning tree, the sequence is either canceling or alternating. An alternating word has form A B A^-1 B^-1 after choosing signs and a cyclic start; it is nonidentity exactly when A and B fail to commute. Direct replay checks each input independently. Two ordinary swaps of overlapping pairs can induce a 3-cycle although neither edge supplies that operation directly.

The safe edge-addition detour from the previous assay adds adjacent C C^-1. It is not a new whole-route operation. This was checked in 93,318 word-insertion cases (including 6 on the path); algebraically it follows for any group. Fast incorporation as a reachable edge and acquiring a new composed operation are distinct: a policy perfectly preserving the route map under addition can hide the change from an endpoint-level learning assay. Changing the port ordering is supplied, not automatically acquired; the result is an exact small illustration of the standard group commutator, not a new functional class or evidence of spontaneous learning.

Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json. JSON preserves witnesses and output distributions.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `bdd68e360847265d595db1bbc830b3bc7e7c95f41cca2d7dfea6b795125bea27`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
