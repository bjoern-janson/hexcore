# 159 · A local intake guard matches full-state supervision in this family

Exact present-safe moves do not guarantee sustained shared service. Under the declared strong state-edge fairness, keeping every currently safe move yields **zero** protected initial configurations guaranteed repeated service on both routes, despite a full-information feasible basin of 563. A scheduler may take a currently safe step that makes later corrections impossible.

A symmetric guard reserves no explicit memory: pause entry to the last (m) private sites of one approach while the other approach's last (m) sites are occupied. It acts only at entry to the region; it places no additional restrictions on movement within or out of it. With (m=1) it guarantees shared service for 460 of 625 states; with (m=2), 103 of 209. These exactly match the full-state supervisory bound in the frozen families, without computing the viable-state table to decide each local admission. The guard blocks more moves (96 vs. 72, and 42 vs. 24) and creates 16 extra deadlocks across configurations that were not in the original viable basin.

The successful radius depends on the physical spacing task. At headway two, radius one guarantees nothing. At headway one, expanding radius one to two drops guarantees from 460 to 225; at headway two, expanding radius two to three drops them from 103 to 53. One fixed priority that lets the first branch circumvent the exclusion offers no guarantees. Wider, stricter admission is not uniformly better. Raw short traces include a currently safe path to a bad terminal component and the edge where the supported guard vetoes it.

**Costs not removed:** atomic permission, an observer with access to the other branch's approach occupancy, oriented route identities, and the exact joint current-safety check shared by all comparators. Fairness is strong state-edge fairness and gives no elapsed time or service-rate bound. The result is a scoped preventive construction, not a way to restore motion in a trapped initial configuration, and not a general theorem about local supervision. Use `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `2242ec785043de785d9362138abff8162a3da246ea7b22d7440c6cd760a128a6`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
