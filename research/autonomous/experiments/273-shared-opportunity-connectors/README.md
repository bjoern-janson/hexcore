# Vacancy exclusion can distribute physical work or wall off an entire opportunity

With two identical mobile connectors, one-station occupancy exclusion improves mean shifted-line service (40.10 actual units in 24 ticks, versus 38.78 with unrestricted co-location and directed receipt) and reduces enacted motion (6.22 versus 9.22). Losing attempts still cost proposals: exclusion made 7.90 moves worth of attempts, not 6.22. Broadcasting the same receipt to both co-located connectors can clamp redundant hardware to one joint, while only one unit was actually delivered.

The same exclusion rule is exactly defeated by a line cut. A working connector remains at the only station between the explorer and the other open outlet. Simultaneous two-outlet service is then impossible on every trajectory; the rule delivers exactly 24 units via the cut. Allowing co-location with separate receipt identity averages 35.29 units, and keeping exclusion but adding a ring bypass averages 42.04 without merging two signals. Positive probability of dual service does not guarantee any dual service in a finite phase. No global future-capacity claim follows from the beneficial shifted case.

The frozen full-current-map policy is a one-step greedy reference, not a true upper bound. It stays still at the cut. A separately labeled exact offline plan, with the same one-edge moves and vacancy rules but without a forced clamp, reaches 45 of 48 units by paying three actual moves and briefly yielding the cut; it reaches 46 without exclusion. See `SUPPLEMENT.md`. This is revised comparator interpretation, not a change to the original trajectories. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. All stochastic and support results are exact finite calculations.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `a855f94eafbc9a9b960d7b0d83da8a46cc6bfb4f4cbcf65de9eb4662bb49136c`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
