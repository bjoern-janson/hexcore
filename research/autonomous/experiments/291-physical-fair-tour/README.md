# The empty carrier's installed path can serve as the fair turn state

In 34 paired/three-source geometry cases, a direct empty tour that waits at its designated source gives the same hard recurrence of effective actions as a neutral dock with a separate cyclic cursor. It needs no separate runtime pointer: its actual position and the directed links determine which physical source can load next. This does not discover an ordering. With two unit-length empty links a two-trip cycle costs two empty moves instead of four via the hub, with the same four payload moves. With empty links of lengths 1 and 3 the same comparison saves no motion. Loaded material work and local remount remain unchanged.

Neither free selection at the hub nor skipping currently unready sources has the same all-effective-path recurrence: both admit exact no-receipt cycles in all tested cases. The skipping examples explicitly record continuously enabled omitted remount actions where applicable; they do not prove weak-fair starvation of a continuously armed source. A source that remains armed cannot be skipped by this rule. By contrast, a short-arm event offset from each real visit can be missed forever despite recurring; retaining one actual pending work bit until a visit restores service at the price of sticky availability.

This is absence of a *separate* register, not absence of turn state, topology, or waiting. See each empty/payload move trace; the graph supplies paths and an effective-action obligation, not external time bounds. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `019a03dbdb1c0125b25c59f56b4ae4fce8d0c87af957ceedcf9ae455083a1936`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
