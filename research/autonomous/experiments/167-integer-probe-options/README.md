# 167 · Restoring the previous state is not necessary to preserve every future observation guarantee

This study forgets the first probe's bit. A new observer gets only the later physical state, from the same uncertain word and schedule set. Compare the full stabilized snapshot and a further one-bit probe on a fixed physical bond. A probe can change either the stored information or merely the way it is accessible.

## An exact test for the full future query envelope

Draw an edge between two original histories if some current observation is possible from both. At a particular actual history, a future Boolean query is guaranteed exactly when the query's value agrees at that history and across all its neighbors. Hence keeping the graph preserves **all** such per-history guarantees. Any new edge can be exposed by the query that asks whether the word was one of its endpoints, evaluated at the other endpoint. The original observation may no longer be physically attainable; keeping its entire graph does not require restoring an old state.

This is a nonprobabilistic use of [Shannon's zero-error confusability](https://homepages.cwi.nl/~schaffne/courses/infcom/2014/Shannon_zeroerror.pdf), not the full [Blackwell order on probabilistic experiments](https://digicoll.lib.berkeley.edu/record/112749). It does not characterize information that can still be read or acted on under a scarce physical interface. For a state-only action without history-selected branching, an original overlap cannot split: both compatible histories have access to the same effective transition from the shared state. Exact Boolean enumeration checks the criterion independently in the replay.

## What the actual physical model does

Of 60 fixed case/bond choices, 38 added at least one full-state ambiguity. But **16** genuinely moved a plateau, gave a one-bit distinction for some same-dose histories, and preserved the whole observation graph across all histories. In two of those choices some possible plates even dissipated squared energy. Restoration was not just omitted in a case that never moved.

With given dosage, a useful dissipative case is four sites, eight pulses, unit injection, two right pulses. The middle bond distinguishes e.g. histories that settle to ((3,2,1,2)) and ((3,2,2,1)). After the probe the first can settle to ((2,2,2,2)) and the second remains unchanged. The entire same-dose 28-word family retains its full-state query envelope, and a fresh side-bond read still distinguishes this pair. No charge-state restoration or first-read transcript is used.

There are real losses too: two same-dose words can reach ((2,2,2)) and ((3,2,1)) initially, then the latter is driven to ((2,2,2)) by the probe plus local averaging. A formerly guaranteed answer about those histories is lost. For the limited future one-bit interface there are both gains and losses: moving a physical distinction into reach of a bond can make it cheaper to read without creating any full-state information. These are counts of frozen histories, interfaces and choices, not general predictive or control guarantees.

Run `bash run.sh`. The output contains query conflicts and explicit move traces, plus comparisons against ideal direct observation and exact restoration with local holding.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `7132c7e910a27a5e98ec7a12650d9613fce3da01ba2a162e836b8d92f046fee9`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
