# 156 · An immediately correct reset can break the next admission

Study 155 could not expose a bad second admission in back-to-back offers. Ordinary movement between offers changes the result. Clearing all (m) previous tags makes the first insertion sound, and every intervening ordinary motion preserves spacing and individual tag validity. Yet that clearing can break a relationship between tags that the cheaper next admission gate relies on.

The exact finite traversal found 549 distinct states admitting an unsafe next hop after a second, physically legal gate-approved insertion in the uniform-clearing arm. The shortest witnesses take two bond visits, both physical hops, in all four two-/three-vacancy families. No such state occurs at one-vacancy spacing where the policies coincide. Distance-clipping on the first insert retained the chain and all certificates; it admitted 4,751 second offers across the declared state graphs without a stale certificate or unsafe hop. Closures finished under the declared cap; raw counts, BFS and weighted witnesses are in `results.json`. This is not a liveness result.

## Minimal witnessed sequence

Use 12 sites with two vacancies required between carriers. Start with carriers at 5 and 8. Insert at 0 and clear both preceding tags (sites 10 and 11). The new carrier moves from 0 to 1 to 2. Inserting at 11 is now physically legal and passes the predecessor-zero test at 10. But site 9 still stores a claim that sites 10 and 11 are vacant. Carrier 8 can use it to enter site 9, which leaves only one empty site before the newly occupied 11. The comparator with direct sensing rejects that very hop; uniform full invalidation at the **second** insertion also prevents it. Replaying under clipping preserves a positive tag at 10, so the cheap second test rejects. Absolute coordinate arithmetic independently checks the spacing in each published witness.

## A bounded general argument

For (mge2), the same pattern scales on (4(m+1)) sites: start carriers at (2m+1) and (3m+2), enter at 0, and let the newcomer make (m) hops before a physically legal entry at (4m+3). The previous vacancy's zero was created by the first uniform reset. A retained capped claim at (3m+3) still covers the new slot; the hop from (3m+2) now violates spacing. This is a construction, not a claim about the minimum hop count for all (m).

Clipping preserves (c_ile1+c_{i+1}) across adjacent vacancies and preserves certificate truth. Ordinary refresh and directed motion also preserve that relationship. A zero immediately behind a site therefore rules out a chain of surviving claims reaching it. The resulting gate is sound for sequential physically admissible openings from such an initialized state, not necessarily live. Same radius and number of possible writes as full invalidation; only the amount erased changes. The spacing oracle, initialization and directed motion remain indispensable assumptions in this assay. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `3ad70ac829954b20b5d5d81a97b3ad7d1dcf116907bf71dc3395bbd3ae47a012`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
