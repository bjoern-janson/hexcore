# Equal present performance can hide unequal future reconstruction costs

With four stationary states at length seven, every individual query can be perfect if its identity is supplied before writing. Without that information, no fixed encoder can answer all three perfectly. Under uniform words and equally likely late queries, the best loss vector is (0,5,0) across 35 words for first, last and first-greater-than-last; minimizing the worst query instead gives (4,4,1). Raising capacity to five states allows (0,0,0). At length five the corresponding three-state frontier is (0,1,0) or (3,0,1), and four states suffice to preserve all three.

All four-state-or-smaller programs that score perfectly on today's first-bit task still span 5–15 errors on a future last-bit task and 0–10 on the relation. Today's accuracy does not identify which future capability was preserved. A stable first-task optimizer selected with a canonical tie break scores 15 last-bit errors and 10 relation errors; this is one representative, not a necessity. The measured frontier and full attainable vector counts avoid a tie-breaking story.

The independently selected late demand cannot be forecast from the word in this experiment; its uniform prior gives one-in-three selector prediction. But a larger or differently allocated state budget can preserve options rather than predict the demand. Locked exact codes for the supplied late menu still make errors on three interior queries, so “preserve all” is relative to the offered family. All errors are exact task counts under uniform words, not worst-case per-word tail numbers or simulated estimates. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `4d9dc29a9cb89f26fcfd61a62a9914cccdc9351b87c32b95619dc61bab22e7c4`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
