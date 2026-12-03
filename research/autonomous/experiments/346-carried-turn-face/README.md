# A carried turn replaces distributed rotor state on trees, not across arbitrary loops

With a fixed local cyclic physical port order, choosing the port after the one actually entered defines a permutation on oriented darts. A hole follows exactly one orbit as soon as the compatible physical contact is supplied. Every tree has one orbit using every edge in both ways: attaching a leaf inserts the two leaf darts into an existing cyclic tour, so induction gives the result. Thus a physical incoming-port holder and supplied turn geometry can replace all mutable per-site rotor pointers on an intact tree. This is the ordinary rotation-system face walk, not a new traversal theorem.

The more precise criterion is *vertex coverage of the specific face from the actual arrival*, not just connectedness or number of faces. Plain rings have more than one dart orbit but each covers every vertex, so all 170 declared ring roles are reached. A triangle with a pendant gate defeats connectedness alone: entering at 1→0 can loop 1→0→2→1 forever while a real stored surplus at gate 3 remains reachable by a different ordinary path. The audited attached-cycle and chord cases miss 60 and 96 roles respectively. Bridged blocks also miss real roles. A genuinely altered one-site turn order can restore these gaps in the chosen small graphs *when one knows which site to reverse*; that selection is an explicit geometry-aware upper bound, not autonomous repair.

The carried pointer represents a local port index, not free memory or intrinsic topology learning. The actual incoming edge can be independently removed while other edges remain, so an invalid orientation needs a genuine reinitialization. Fairness, physical contact latency, and multiple real holes are outside the simple one-dart lifetime proof. The result can remove distributed mutable state on trees while charging static turn geometry, local stored orientation and actual movement time.

Run `bash run.sh` (standard-library Python). Frozen scope, exact dart orbits, finite calendar trials, stored bits, physical moves and explicit connected misses included.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `bb049d21e8f5e578b159abf633ff6f8ffe41804b432e40870bd20842ed36d905`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
