# A one-tick urgency bit is sometimes too late even for the best causal policy

Across the 1,959 exactly feasible tapes, the best policy based on the full history of current open routes completes 1,692 tapes. Add each live route's last-tick flag and the exact optimum rises to 1,947, but no such policy completes every feasible tape. These are aggregate maxima on the finite test set, not probabilities for future environments. Width at most three makes the two-tick aperture plus “later” fully distinguish all possible remaining durations; both that aperture and full deadlines complete all 1,959. The two-tick result is not evidence that lookahead of length two is generally sufficient.

In a minimal matched pair, two routes open together at tick two. One closes before tick four, and the other stays open through tick four; their roles reverse across the worlds. Both are currently open and both survive another tick, so their one-tick urgency observations are identical. A third route opens only at tick three, and can be served only then. To complete all jobs, the tick-two choice must pick the earlier-closing route, before live occupancy or its one-tick flag distinguishes them. Each world alone is feasible, and every singleton policy witness and full winning policy replays. The relevant early information is which action to take now to preserve a future option, not which currently available route works.

Each tape admits one transfer per tick, never supplies future arrivals, and evaluates completion once per route. The solver explicitly enumerates all causal branches; the supplied full-deadline conventional control remains the stronger baseline. Run `bash run.sh` and verify `MANIFEST.sha256`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `c068d094a87cfd626a265a4cee477da86d6f6ac3158335f8483f1cee4819d593`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
