# Symmetric allocation is insufficient evidence of eventual service

A courier with independent fair choices will eventually serve a continuously ready competitor with probability one and leaves one expected intervening other visit. It has no deterministic waiting bound. A sticky symmetric source can have *exactly the same stationary marginal symmetry* and arbitrarily worse conditional waiting: with conditional switch chance one eighth after a visit, mean intervening visits is seven; at zero a stuck selection never serves the other route, conditional on the old branch. A continuously chosen cyclic position instead bounds other visits at one from arbitrary initial direction.

Positive odds at every selection do not suffice either. If the successive conditional switch hazards are 1/(n+1), the survival tail is 1/(n+1): eventual service almost surely, but infinite expected delay. At 1/(n+1) squared, the survival tail is (n+2)/(2(n+1)), so nonservice has limiting probability one half. A uniform positive lower bound on the conditional hazard supplies a geometric survival upper bound without independence, provided the actual local jobs finish. These are exact constructions, not physical noise measurements.

Applying a fixed material quantum multiplies finite visit work; it does not turn a probabilistic tail into hard elapsed time or replace an explicit guarantee with observed balance. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `ac210037b11f893b96916d07eebffe3ab7306ed6aa3901e2209a6d940d421d7e`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
