# Unscheduled fuel ingress can replace the split preload, but not the split geometry

With two empty two-unit banks, allocate each offered unit toward the bank opposite the one currently selected for drawing, spilling only into the other bank when full. Under arbitrary interleaving, either tested threshold (2 or 3) reproduces the calibrated actual receipt from study 200 after two recent reloads. No phase clock or prepartitioned charge is required. Four one-unit arrivals and two two-unit arrivals both work, as does a single batch that fills both banks. Same-bank priority and the common four-unit reservoir fail under smaller arrivals. Fixed alternation works and supplies offer order rather than sensing pressure.

In the additional fixed-priority control, both pinned priorities fail for one-/two-unit arrivals at threshold 2. At threshold 3 a simpler passive geometry works: fill bank 1 first, then spill into bank 0. Both initial buffer states (1 and 2) keep bank 1 closed to drawing until bank 0 has received enough, ensuring the reserve needed later is already filled. Thus adaptive ingress is dispensable for the calibrated fixture if the draw threshold and passive priority are jointly chosen. At four-unit batch both pinned priorities pass. Every locked configuration still fails all tested other reloads and the six-step pair; no claim of autonomously learned topology.

The raw table preserves shortest failing witness (prioritizing an irreversible false receipt over absence), exact initial charges, threshold, conservative offer/reserve accounting, and the staged comparator. Offer and withdrawal mechanics are idealized atomic transitions; the finite four-unit opportunity, priority spillway, integer caps and local threshold remain supplied. `bash run.sh` uses only Python 3 and standard shell commands.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `d76ca427afe3cd587c048301b15aed48efe7d10866f06dd176a108dc4ad00861`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
