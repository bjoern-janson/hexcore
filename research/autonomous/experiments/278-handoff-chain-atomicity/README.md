# A two-body handoff does not scale into continuous passage through a chain

With n working cut stations between an unassigned connector and its new target, the only vacancy starts beyond the cuts and must end upstream. Under strict occupancy, that vacancy cannot appear at any cut during the handoff. The next state that reaches the target must therefore move the vacancy across all n cuts in one atomic state transition. On this path it requires moving n+1 adjacent carriers together. The two-body primitive bridges one cut but fails already at two, regardless of iteration count.

Serial adjacent motion can get there with n+1 one-unit steps, but it vacates each old station once during its internal motion. Inspecting only the beginning and end hides those n interruptions, not the physical absence. Partial handoff chunks cap simultaneous participants and trade this for more internal phases. A directly supplied bypass edge costs one adjacent move in the enlarged graph and preserves all n original holder identities; any complete shift along the path replaces all n old holders despite restoring occupied stations. The baseline and both escape routes explicitly change different requirements.

The proof is for the sealed one-vacancy line family. Atomic state labels do not prove uninterrupted real-world transport during a finite-time physical movement; a novel implementation should account for that interval. Replay enumerates footprint caps and both continuity regimes for n=1..12 with complete identity traces. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `2aa39f1bbcf6b3a48e634d48c270511b2e9f46893e44b32417e54a91a8fea4a9`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
