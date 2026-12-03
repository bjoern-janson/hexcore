# Finite fuel composes in one reloaded state, not across the reload boundary

A retired one-bond writer, continuously attached reversible escrow (capacity 4), and two preloaded reserves of 2 units each served the hidden P4 five-step pair after two common reloads. A fixed occupancy threshold of 2 or 3 chooses which local reserve supplies the *same* two-unit pulse to the *same* inlet. At most two pulses are dispatched and every arbitrary interleaving settles to the required irreversible receipt, with no external clock, cutoff, launch command, or settling barrier. Blinding to either reserve dispatches one pulse and misses. All tested common-reserve designs fail in this reloaded case, even with a supplied settling barrier. This is a finite design win for separately limited options, not different pulse actions.

Across 20 declared configuration groups, timed feedback serves 12, a common reserve serves 2 and a split reserve serves 4; all those configuration-level wins survive arbitrary interleavings. Individual maps did lose benefits when the barrier was removed: 81 common and 244 split serialized winners become 76 and 204 respectively. Frequencies are design/threshold instances, not independent trials. No common or split reserve serves after one reload or under the joint h=1,2 hidden context. No joint winner was eligible for out-of-grid transfer. Locked wrong-label prevention is exact on enumerated support, not a population confidence claim.

This eliminates an explicit scheduler in a narrow fixture, not its computational burden generally. The supplied topology, initial resource partition, local threshold, paused history writer and equilibrium starting ensemble remain. The split design effectively records spend separately by occupancy region. The simulation tests an abstract local valve, not a physical prototype.

Run `bash run.sh` to validate the frozen protocol and replay the result. The raw report includes every winning wiring/stock assignment, blind ablations, and representative defeating assignments.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `8f6c00de400c17f8f4bb63054c13f3cb531119277fb2fad1cf763dae0f88573a`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
