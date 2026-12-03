# Expressive cut: ordinary gates versus the event scheduler
Fixed, reversible NOT and CNOT on three wires have exactly 1,344 reachable permutations and eight two-input c=0 readout functions; they cannot express AND. Add a supplied data-dependent choice to enable CNOT(b,c) when a is high, and the closure is 40,320 permutations and every two-input readout. The event selector is a computational primitive: it is exactly a Toffoli operation implemented by an input-controlled gate. No useful new operator emerged in this exercise; the baseline must be allowed to use the same selector before crediting physical organization for new expressivity. Gate-depth census counts reserved instruction slots; a selected event includes one extra selector read and optionally one stock gate. Paired donor replay preserves marginal activation rate but drops AND accuracy from perfect (4/4) to 12/16 Cartesian combinations.

The first run surfaced an error in a replay assertion, not a held-out finding. AMENDMENT.md and the initial run preserve the version. Run python run.py fresh.json and compare to RAW.json after checking both freeze and latest source hash.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `3f743f36c167b4a787ded01db60253b9248ec5f07c4ebc406f8c14917beacac9`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Only private workstation paths in unsealed transcripts were replaced; see PUBLICATION.md in the archive.
