# Study 3249 — Bigger buffers can hide the evidence a caller needs

A late request wanted the parity of the real cumulative effects at a named cutoff. Later old jobs kept executing. Without an actual cutoff in the sidecar, merely reading current parity at the deadline gave wrong outputs. With a cutoff, more genuine storage or more processing time generally helped the strict FIFO deliver old effects.

The surprise was in the observer baseline. With an actual one-deep FIFO, the truthful queue-present flag gave exact occupancy. Combined with genuine departure and drop receipts, it recovered the cutoff from every driven fixture, all 1,152. Widen it without improving the sensor, and a queue-present flag no longer distinguishes one from two pending. At zero deadline slack, a two-deep FIFO's exact full-history observer fell from 384 to 324 safe outputs; a three-deep fell to 322. This is not a claim that buffering destroys information: it exposes less of the state through that particular interface, even as strict physical storage improves. All drop signals are truthful paid information, not discarded evidence for free.

All 2,304 histories independently verified by explicit FIFO service assignment and exact observation preimages. See FIXTURES.md and sh replay.sh.
