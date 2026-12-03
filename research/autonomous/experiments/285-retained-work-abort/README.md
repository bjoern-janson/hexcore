# Durable physical work lets bounded safe attempts eventually cross

A carrier can make only k forward attempts each visit, safely withdraw, and let its competitor actually return and cross again. With a barrier threshold q, a physical crossing takes a fresh attempt after q work units have already been deposited. If backout erases all work, universal progress holds only when q<k. If partial work remains attached to the same physical barrier, any finite q succeeds under the matched fair retrial, while each local interlock hold stays at most k+2 physical steps. With one allowed attempt and q=8, the carrier safely backs out eight times, transfers one new unit each visit, and crosses on the ninth; no visit holds the competing traveler through all eight future failures.

With leakage of ell whole units on each real backout boundary, success in the steady threshold model is exactly q<k or k>ell. When q>=k and leak meets/exceeds deposit, an exact boundary loop prevents progress. Independent full reset can likewise defeat universal progress while successful paths under a no-reset schedule remain. Reusing the same physical stock across threshold changes differs from working on a distinct location; the corresponding test accounts for both possible retained stocks. A blocked reverse path still defeats the hold bound. The terminal retained work unit balance is explicit, and the two genuine competitor steps between visits count as a supplied recurring interface.

This is conditional passive accumulation, not prediction or free resilience. It pays durable stock, work, many physical interactions and changes to what the environment will retain. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `4ede6e63279b9b8dad5ed7781164fc850e1c66ae3517ac6981a831cf80d3a321`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
