# Local composition switch: results
One swappable junction is useful but not generally sufficient. A single transposition of successor arcs toggles the permutation parity, so it cannot make one full orbit into another full orbit on the same dart set. Two simultaneous swaps **at one vertex** can change the circulation and the computation without exposing a split, but preserve the parity at each individual vertex. Two coordinated swaps at different vertices can change the two respective parities while preserving total parity. This explains a real mechanism tradeoff, not a new elementary parity theorem.

| Graph | Neutral starts with nonidentity somewhere in the one-tour space | Can reach by same-vertex atomic edits | Can reach by arbitrary two-swap atomic edits |
|---|---:|---:|---:|
| Theta | 540 | 72 (13.33%) | 540 |
| Two triangles sharing a vertex | 936 | 72 (7.69%) | 936 |

No binary additive route had another operation to reach. Three-state edge maps were fully enumerated. Neutral input means a starting turn table and a fixed action-label assignment whose current whole-route map is identity. Same-vertex reachable gains took one atomic edit; arbitrary placement reached all target cases within two. Both controllers were given the existing layout for the exact graph search, so existence does not imply a minimal controller can find the safe edit. In these exact graphs, components within the one-tour state graph under single-vertex double swaps correspond precisely to accessible per-vertex parity vectors (secondary analytical check after the assay, included separately). The one-tour invariant is assessed only between atomic writes, no token is in flight. 
Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json; python3 check_parity.py.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `d0892081cb9945737a4957b096c3a401c0b1d202c2126be312d4d1d3ac0cccd6`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
