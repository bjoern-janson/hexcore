# Finite controller memory: exact results
The controller sees a single binary moved/not-moved output from the previous action. No previous action index, clock, label, belief store or other input is provided. State counts below refer to internal controller modes, not the input bit or transition table. A dash means universal terminating reset is impossible under the tested memory bound, not just that no equally fast solution exists.

| Path length (vertices) | One mode | Two modes | Three modes | Unrestricted minimum |
|---|---:|---:|---:|---:|
| 3 | – | 4 | 4 | 4 |
| 4 | – | – | 4 | 4 |
| 5 | – | – | 7 | 5 |

A single mode cannot offer two different swaps and the STOP instruction because it has only two possible inputs. Each edge of a path is needed somewhere to drive its far side to endpoint zero. At three vertices, one auxiliary bit (two modes) is sufficient. At five vertices, three modes suffice but cannot match the unrestricted optimum: lowering internal memory can cost real actions, even with no sensor map at all. The bit-only controller is compiled using the known path and endpoint; its rule table is itself information, and is not included in the live mode count. No claim is made about four or more modes at five vertices.

The exact search assigns an entry only at its first appearance for some start, unless a known partial trajectory already fails by wrong stopping position or repeat of (physical position, controller mode, prior bit). Omitting never-used entries preserves completeness. An independent full Cartesian table search checks 3/4 vertices up to two modes. Output contains maximizing traces and winners; mode-null entries are unreachable.
Run Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `659f00074d9ad36ddfcb3663dd7b33737ff71765b4d8b75e205139e80e5246c0`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
