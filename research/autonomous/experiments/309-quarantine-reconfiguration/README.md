# Individually safe options can be incompatible, and a switch can cost real temporary capacity

With w parallel stale ports per branch, one safe productive arm needs w+1 shutters: close all of its stale ports and close the other root. Keeping both open safely needs 2w shutters. For w>1, each outcome is therefore reachable alone at w+1, but there is no one physical preconfiguration that retains both. This realizes the larger-geometry case missing from the small simple-graph grid of study 308.

At w+1 the left-only minimal cut cannot take even the first ordinary toggle: opening any current shutter admits a stale path, and closing an extra shutter exceeds the budget. Two physically simultaneous exchange operations and actual intermediate changes can escape without increasing capacity; a spare shutter also lets serial changes escape. The minimum toggle count between the specified configurations is 2w+2. Keeping at least one branch open at every intermediate state is stricter: the exact minima are 2w with atomic exchange and 2w+1 with single toggles. If the opposite branch is needed after reveal, “each was safe alone” does not guarantee an affordable safe policy between them.

The proofs and area bounds rely on supplied closure grain, separate parallel ports, and discrete atomic boundaries. Old-state inaccessibility, total foothold and true intermediate branch service are checked separately. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `b8c3910239ee47dabfc20c1eb0ec79a48d6a427e50dc69ad5955e158a5ede767`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
