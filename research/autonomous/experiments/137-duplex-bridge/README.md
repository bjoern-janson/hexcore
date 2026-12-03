# A guarded bridge needs two shared slots, not four reserved by direction

In the two-ring model, one tap advance first consumes from the opposite stream if available and then sends a new outgoing payload. With no inhibition or loss, let X count A's advances minus B's. Pending A→B is X minus its running minimum; pending B→A is its running maximum minus X. Their total is exactly the range of X, bounded by two independent of initial attachment phase under the neighbor guard. Some paths use two slots. So two dynamically shared slots can replace two independently dimensioned queues of two each, provided the event can inspect direction, preserve each FIFO order, and atomically consume before emit. This is a joint physical bound rather than addition of two worst-case isolated occupancy calculations. It imposes no absolute epoch.

One shared slot plus local backpressure worked exactly in the finite support: 17,820 visited states, zero deadlocks and no loss. The slot physically stores the turn (valid plus direction). After it fills, a side must consume the opposite sender's item before it can emit; mere pulse counts are not a replacement for that status. Under site-fair offers, absence of freezes and the connected guard's bounded differences imply infinitely many advances at each tap; queued items then get serviced. No upper time bound follows from fairness. With no backpressure the one-slot comparator encounters 1,560 overflow edges.

Across 512 matched tapes of 512 offers, shared two-slot nonblocking delivered 14,108 payloads, one slot with backpressure delivered 13,648, and one slot with dropping delivered 12,038 while losing 2,576. The blocking arm withheld 5,640 local offers, emitted fewer items than the nonblocking arm, and still had 512 pending at termination. Some offered work becomes waiting, not solved by counting only accepted writes. State search and a separate event replay agree on the modeled phase transitions; exact queue formulas are checked operation by operation in the two-slot control.

This is conventional shared buffering and local turn/backpressure, with an exact tighter capacity bound from the actual physical timing law. Dynamic shared slots, coherent valid/direction checks and an atomic scheduler are real resources, not free consequences of counting wraps. Frame-specific winding patterns, link geometry and prompt transport are supplied, not acquired. The experiment is terminal for tuning this fixed ideal bridge; delayed independent packet flight or asynchronously skewed readout is a different interface and cannot borrow these guarantees.

Run bash run.sh. Python 3 standard library.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `27f872207a152fa5edfeffc13a6ec814a42ec7c6a717aba6b207c1b624b715c3`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
