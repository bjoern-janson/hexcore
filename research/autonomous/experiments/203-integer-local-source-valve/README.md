# A fixed inlet threshold makes split fuel unnecessary in the calibrated task

One guard out of 74 survives: enable the existing two-unit inlet pulse when the inlet pressure is **at most four** and fuel is available. The only fuel storage is now a common four-unit reservoir. For every integer offer from 4 through 10, all ordered packet partitions into chunks of one to four and every material/dispatch interleaving give the correct irreversible outcome for the P4 five-step h=2 pair. There is no cutoff, transition detector, or separate clock. Locked unchanged, this rule fails at every tested dose in every other reload/history context.

Both histories initially permit the first pulse (inlet pressure 3 or 4). After this equal action the quiet history remains at inlet pressure 5 and cannot draw again; the true history can reopen at pressure 4 after a real material transfer, and a second draw reaches the sink. Thus the installed threshold does not initially classify the truth, even though the full local pressure values could distinguish this narrow pair. Without throttling, even a perfect pre-action label used as an always-on/off selector can miss a genuine demand: two rapid active draws can run ahead of the medium.

The previous split-well design fails after six offered units; the fixed local valve removes those two separate stores and routes in this direct replacement. It supplies a differently placed pressure constraint and retains the common store, precise four-unit headroom, history-preparation period, mounted escrow, and atomic valve. All-schedule guarantees are finite (4–10). An unbounded-supply invariant and the minimum necessary buffer capacity have not yet been claimed.

`bash run.sh` runs local tests and writes the exhaustive results, diagnostic initial states, and full locked comparison without third-party dependencies.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `40a03f14bc51b846edd98cefa602da912a5deed52714ed935c46f2ce16b85128`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
