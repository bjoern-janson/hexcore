# A cap on fuel stored is not a cap on fuel spent

The successful study 201 fixed-priority source at occupancy threshold 3 serves this pair for exactly 4 or 5 offered units from the range 0–10, even allowing every ordered packetization into chunks of 1–4 and all interleavings. Underfeeding (0–3) misses real demands without false receipt. At 6 or more, replenishment can make a wrong sink receipt irreversible. Opposite-priority adaptive ingress has the same 4–5 window for both tested thresholds. The failure survives forcing material to settle after the initial four units before allowing more fuel. Refusing all offers after four at the boundary preserves success up to ten but supplies a budget.

A short false trace with six units fills both two-unit wells, draws from the initial open well, refills that just-drained well with the remaining two units, draws again, then transfers to the irreversible sink. At the end the other well can still contain two units. No instantaneous capacity ever exceeds four. A later offer cannot undo a false irreversible prefix, so the open-family safety failure extends to all larger offers by postponing any added fuel until after the witness. This claim is about this fixed physical design, not all capacity-constrained devices.

Fixed alternating arrival means bank 0 then bank 1 by arrival index, not by units delivered. It can match the valid range when external packets are all one unit, but with arbitrary sizes has additional misses or false results. The raw report includes shortest failures and separate terminal maxima for draw count, refused quantity and stock. `bash run.sh` performs deterministic replay.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `1d72e56b421078d6d8582a4e4f6bb8e1541d3deac1a3a9f149eeb89365e336ef`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
