# A temporary rewire can write the original register without pulsing a cell

The receiver starts from exact guarded-only snapshots previously obtained from a donor with unknown sign. Its original winding is zero in every snapshot. Three distinct one-2-opt choices keep the same five vertices, degree of each site and physical anchor edge 0→1, changing two removed and two added edges; this is real topology, not renaming handedness. The experiment commands no individual phase write. Ordinary guarded transitions use the current adjacency only.

1. **Keep the new cycle:** immediate nonzero winding can encode previously transient structure; from the 64-call snapshot the best fixed anchored alternate has .10809 matching-direction success, or .16522 with the best calibrated state-based splice. That is a different physical circuit and coordinate.
2. **Restore the original cycle after allowing local motion:** at the 32-call snapshot and 16 extra attempts, a fixed splice writes the correct original direction with .09035 success, or .11846 with a calibrated single choice of splice. The latter is larger than the one-pulse optimum .08418 at that one deadline in the predecessor assay; at 64 or 128 the best available electrode-pulse policy is stronger. Two edge removals/additions in each switch, two switches and a stable anchor are different resources from one electrode, so this is not a hardware efficiency comparison.
3. **Restore immediately:** exactly zero output throughout the frozen cases. No read convention created the persistent effect. Short constructive witness: start at phases (0,0,2,1,2), splice to anchored (0,1,2,4,3), apply the single *ordinary* allowed step at site 0, and restore. The original loop now has positive winding. Every write was a change in contact or an allowed local step. At 128 with calibrated splice the 16-call success is still only .09598; fixed splice TV is weak, not a robust direction transfer.

The topological path creates access that the old invariant excluded. The profile does not show a medium selecting its own splice or recovering safe operation across physical partial-switch faults. An externally staged two-edge surgery is an actuator supplied by this experiment. A simpler break-and-heal control is an open follow-up.

Replay with Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. snapshots.jsonl is byte-identical to the sealed Affordable Write input; summary.json stores exact fixed/selected/known-target scores, wind distributions, and one independently replayed witness for each alternate physical cycle.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `c9089df6a9da09a45fbf445bb337e605e7444bc2e32a826de21dd23955b1658f`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
