# Checking pairs can miss a five-world correction failure

**Result.** In the reversible `S4/1` pressure fixture with five histories and capacity two, worlds numbered 0, 1, 2, 7 and 9 form an exact minimal obstruction. Every four-world restriction admits a shared contingent correction within three settled pulses and six charged units, but all five together do not. This holds both without observations and with a one-bit local occupancy threshold. An exact-local view still admits a four-world obstruction in a different fixture (reversible `S4/1`, five histories, capacity four). The solver charges physical actions and treats every admitted material successor as possible; it does not merely compare final actions.

Scanned 33 of the 36 frozen ensembles; three exceeded the declared 16-world exact subset limit. The blind, threshold and exact-local modes respectively yielded higher-order cores in 7, 12 and 10 configurations. No *whole* failing ensemble was pairwise compatible: the witness is a minimal physical subensemble, not a claim about all histories of the fixture. The exact complete-current-state oracle yields no minimal cores larger than pairs here. Distinct states separate before acting, while identical complete states either carry the same goal or form an opposite-label pair; unreachable singletons remain possible.

The finite obstruction shows a limit of validating correction pair by pair. It does not show real Hexcore environments generally need high-order testing, and does not identify which cheap resource repairs the witness. The list of exact indexed worlds and all inclusion-minimal cores is in `results.json`. All successful proper subsets of every reported core are independently recomputed by the exact solver during replay.

Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only; the manifest binds the frozen protocol, sources, tests and raw results.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `a7c08f52562a156db05179aa27837974e4f3e73514c705456188892db47296fd`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
