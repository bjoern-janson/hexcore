# 157 · Joining two safe routes makes them unsafe in two different ways

Two closed exclusion routes are safe in isolation with vacancy certificates. Join them along a directed segment and **an ordinary move on a valid route** can invalidate the other route's certificate. No external insertion, silent fault, or stale restoration is needed.

Among 1,444 individually spacing-safe first hops on the joined layouts, 144 left a stale tag. In 72 follow-up move instances the cached rule then allowed an unsafe hop that a fresh **forward** read would reject. For a concrete two-vacancy example, let the common site be 0, A's route ((0,1,2,3,4)), B's ((0,5,6,7,8)), and let carriers start at A4 and B6. A4→0 is physically safe. B's site 7 still claims 8 and 0 are empty; B6→7 then breaks the declared spacing. Clearing only the alternative route's nearest tag misses this length-two claim. The exact witness and absolute route paths are in the raw output.

Clipping previous certificates on the **alternative incoming route** to their new geometric limit eliminated every stale-tag effect with 166 extra tag inspections and changes in this sweep. It still permitted 220 unsafe follow-up hop instances caused by actual rear-approach interference rather than stale data. Even full recomputation of all forward certificates yields 280 unsafe follow-up instances, since it enables additional candidate moves and still does not inspect whether the other route can tolerate the new occupation. Before conditioning on a safe first move, 122 initial forward-authorized hops were already unsafe for the same rear reason. A full occupancy safety oracle rejects those; it is an external comparator, not part of the composed protocol.

Separated cycles matched route lengths and allocated the same number of route tag slots. They had neither failure, but paid one to three additional physical sites per paired layout rather than sharing a segment. Shared predecessor support needs no additional invalidation in this topology: a valid preceding proof could not already cross the old occupied source. A distinct incoming approach changes that argument.

**Scope:** certificate validity and compatibility of actual movements are distinct. Repairing the first is not sufficient for autonomous composition. Route assignment, deterministic forward transit, atomic occupancy moves, and labels of alternative approaches are supplied. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `16756476acef242e3a9a922ef3bb1fe51865f387181f8bdd444740a3dd08cc11`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
