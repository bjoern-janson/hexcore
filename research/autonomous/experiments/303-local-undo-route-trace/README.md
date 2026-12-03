# A rooted physical tree can clear its own eligibility marks through actual return

On a rooted tree, make the parent traversal toward the source clear its local edge bit, and passage away from the source set it. Induction gives the invariant: after any walk the set of bits is exactly the simple actual root-to-current route. Real return along parents therefore visits and clears each bit. If the trip actually succeeded those contacts also match the independent loop-erased path credit; if it failed the same return clears them without falsely rewarding it. No full saved path or whole-map clearing sweep is needed in this scope.

An installed chord breaks the invariant. The outbound walk 0→1→3 and actual return 3→0 leave 0–1 marked even after reaching the source. Outbound 0→1→3→4 can succeed, but a return 4→3→0 matches only part of its actual credited path. In the complete seven-move loopy test, 1,319 of 2,680 reachable prefixes differ from the actual loop-erased path; 1,107 shortest-reset traces leave at least one mark. Neither preserving a direction label from the earlier tree nor a shortest new return constitutes safe cleanup on the expanded topology.

Parent direction, one bit per edge and actual traversal remain supplied. The result is a cheaper distributed implementation on verified tree geometry, not a way to discover the topological condition or infer causal necessity of arbitrary trails. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. All finite results independently regenerate.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `960ac663b416ad2d5e9da974ed6641b3e0626c0bf915c9491a10ff7cf6865a57`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
