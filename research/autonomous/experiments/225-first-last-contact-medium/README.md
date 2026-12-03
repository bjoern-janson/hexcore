# A local first-contact mechanism can serve the endpoint task, but physical order does the work

In this independent discrete packet model, every symbol is a real one-unit oriented input. One virgin contact, a permanent rejecting outcome, and two overwritable tail states after a positive first contact implement the endpoint predicate. Contact consumes an input unit; a separate supplied output unit is only credited when physically transferred, not when the detector briefly signals. The mechanism is designed, not learned.

All 10 five-step and 35 seven-step equal-dose words work if token contact is atomic on arrival, or if delayed contact consumes an ordered FIFO and the terminal grant waits for it to clear. Atomic contact uses no queue; the FIFO can hold all five or seven units under the same arrival support. Removing the completion interlock makes 3/10 and 10/35 false deliveries possible, even though final contact still has the correct label. Two independent orientation lanes with identical total pending capacity fail every word robustly: they expose a different service order than arrival. First-only and tail-only ablations also fail the full class.

The payload and the terminal offer are external framing, and a bare supply of visible tokens is not enough. This model specifies local contact responses as a conventional benchmark; it makes no argument that those responses emerge from pressure alone. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `138025b809fca3728330a26ad477b7c14eadad55014808de5f272f3d17b94a0d`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
