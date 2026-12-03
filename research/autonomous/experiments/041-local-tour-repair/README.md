# Local tour repair with time or a short local trace
From 329 distinct connected, two-cycle turn tables, seeded one probe per tour and tested all 8,640 orbital phase pairs. Equal-speed coincident-only detection misses a viable merger forever in 5,304 (61.39%) of them. A topology can contain ample crossover points while temporal phase alignment hides every one. Any actual coincidence of different-tour arrivals certifies a correct local splice: swap those two incoming ports' successors at that vertex. No topology map needed after distinct-tour origins are supplied.

With one frozen first-witness slot per visited vertex, all phase pairs were repaired by tick 9 (18 total traversals worst). One slot needs empty/occupied status plus the witness color and a local port identifier, conservatively four bits at degree four; natural encodings may combine flags. Storage is only required for this repair epoch and must be cleared or invalidated before another.

With no per-vertex witness storage, one probe held at each position long enough for the other to make a full lap. All 112,320 phase pairs crossed with the 13 clock phases repaired; worst 119 ticks and 129 traversals. The clock period is based on the disclosed 12-dart bound, uses four phase bits if implemented as a local counter, and each probe must have the proper fixed identity/speed. Higher time/energy is part of the price of removing site memory. The seeded cross-tour distinction, calibrated observation, incoming-port identity and atomic repair were common assumptions.

Independent 50% wait jitter restores eventual opportunity without a deadline guarantee. Exact probabilities are integer path counts; the per-tick probabilities are divided by 2^time, and aggregate averages give each distinct table's valid start pair equal weight. The worst miss probability at tick 64 still exceeds 14%, so eventual uniformity is not a cheap hard guarantee. This also distinguishes potentially useful desynchronization from universal reliable recovery. No claim for concurrent damage, ambiguous initial membership, or lost probes.

Run Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json. Includes the source of the previous standalone graph generator and recorded counterexample trajectories.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `d8a634d7c9b5b2be33ed526da76326bd309277ee093a7a5ee3fb087ba5bcb615`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
