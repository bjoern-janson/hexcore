# Reuse requires a terminal boundary, not a reward receipt

Atomic routing and reset correctly serve all 2,025 independently paired frames. The terminal input unit follows the physical contact, is delivered when eligible or absorbed otherwise, and returns the contact to its virgin state in either case. An output-dependent reset fails: a quiet frame can leave a stale first-contact state that defeats the next true frame. Reset without considering output routes may also be wrong even when the next frame becomes writable: separately enabling reset and terminal routing without preserving eligibility succeeds for only 38 of the 2,025 paired cases.

A one-bit captured eligibility, plus a pending terminal unit with local finite backpressure, also serves every pair. It carries the past decision across reset while later data may be consumed. The next terminal use must still wait if that unit remains pending. With an atomic end contact the mechanism needs neither holding state nor that second wait. Correctness extends by induction for arbitrary concatenations in this grammar: at every handled terminal the next contact is virgin, and any pending captured result is insulated from new frame data and must route before another terminal can overwrite it. It is an intentionally supplied reset contract on interaction, not a general reward learning mechanism.

Physical fuel is counted once per terminal token, whether sent to the recipient or absorbed. Neither true labels nor frame indices are available to the route mechanism. Raw outcomes retain the four combinations of frame lengths and exact counterexample traces for unsuccessful modes. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `7f37a9a3b0e9e456bc5ac90e50c7830bf57966abdcd772975e3ec3a7f9a72385`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
