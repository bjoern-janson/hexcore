# A local eligibility bit can replace a trajectory set, but not its provenance

In one-at-a-time transport, starting every visit with cleared per-edge bits gives exactly the same movement and actual return eligibility as preserving that packet's outbound edge set. Exact per-packet stamped local cells also match those traces. This removes a separate transient edge set, but a sweep pays topology scans and clears: in the third forced stable phase it averaged 229.45 checks and 91.92 clears per seed. Per-edge stamps avoid the sweep with a wider local state (up to seven serial ID bits in the bounded replay). Real movement was still needed in every arm.

Clearing only what a returning carrier touches leaves unrelated scars. In the same forced stable phase, that gives 2.14 credits per seed on edges not used by the same outbound packet, versus zero for an exact fresh sweep or matched stamp. The fixed directional detour is not turned into a useful *outbound* connection by filtering it. In actual overlap, a single local mark can refer to an unsuccessful different actor; one stamped entry can be overwritten by a second actor, which loses the genuine first credit. Two-entry identity coverage resolves that two-packet witness at a cost. Recycled color values need a real no-stale-use window rather than silently re-identifying old work.

This compares intersections of real paths, not causal necessity of each marked step. Raw true walks, partial scratch cost and held-out contamination are preserved losslessly. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `2a1f35a0c6b28b222d6018fd3e4fcc11870cbec5f19525a1171cb3662ae1f23f`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
