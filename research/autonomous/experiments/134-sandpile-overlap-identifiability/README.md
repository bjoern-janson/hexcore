# Hidden mode-switches can defeat every decoder on the original sensor

For the fixed recurrent 17-site AND/OR path, grant the observer the actual query label and an unlimited decoder. There can be zero or one unannounced mode-changing grain in any inter-snapshot interval. Even under this stronger sensor model, the original three-site observer (either pooled OR or raw bits) cannot always recover the start-mode or completion-mode answer. Ordinary longer queries, tested through 36 snapshots, do not fix it; the direct collision construction works at every fixed length n>=2.

If phases m and m+1 are indistinguishable in one snapshot, a world starting at m and switching after the first snapshot joins the same phase as a world starting at m+1 without switching. Their entire future can be identical but their initial answers differ on the same input. Conversely a switch in the last interval can make two identical prefixes end in adjacent indistinguishable observations with different final answers. This proof assumes an unannounced switch at the boundary, a recurrent start, and an even common query increment. It does not show a failure under an externally imposed exclusion window or a reliable separately supplied switch signal.

To avoid these paired histories the fixed sensor must separate every adjacent phase, including the full-height state with no hole. Raw site heights can do so exactly when the selected hole positions cover the 18-cycle with the no-hole vertex unavailable. Minimum nine sites, unique at that size: odd positions 1,3,...,17. A pooled OR also succeeds on exactly that alternating support. At those nine sites, a hole is present iff the phase is even, so the first or last intended mode is read directly from one pooled snapshot; the original operational answer then follows with the separately supplied input label. This is a comparator, not evidence that the old local decoder knows its label or that a physical device can perform the nonlocal OR for free. Exhaustion of all 131,072 supports and all declared traces checks the lower bound. Original support collision witnesses were verified through two direct toppling orders.

The observation, trusted boundary timing, and coherently maintained reference bit are alternative costs for different interfaces. Removing quiescence from the original support is not a decoder-optimization problem. No claim concerns arbitrary analog sensors, a transformed physical motif, destructive readouts or additional visible events.

Run bash run.sh. Python 3 standard library.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `b7d6781a51b09ba91a057a16e9577501d98b38193c57c50435deea1ee09cc60d`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
