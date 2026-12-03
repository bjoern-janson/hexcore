# Prepaid relaxation buys faster stable choices and stale early ones

A unit drive maintains two local first-order states, each following its own branch gain. After eight warm time units, a supplied common threshold sweep and one-shot grant picks a branch by first crossing. The threshold is an additional physical control, not a way to silently retain the earlier single-input model. Reads at each tested delay are counterfactual and don't alter the continuing state. Numerical integration independently checks analytic trajectories and threshold roots.

- **Stable gain:** all 8 rate/orientation cases pick the right branch even with a separate cold initialization. Warm material improves the worst grant time at the immediate request from .2174 to .0834 units; the benefit here is latency, not accuracy. The eight-unit prepayment is counted, not invented as free work.
- **Abrupt reversal:** the same warm device initially chooses the old wrong branch on all 8 contrasts, versus 8/8 correct in the sampled separately cold baseline. At delays .25, .5 and 1 it reaches 2, 6 and 8 correct. Right at the regime change the old warmed state is identical between stable and reversal alternatives; an instantaneous read of that stored state cannot determine which regime came next. A derivative or different physically exposed cue is a separate interface. For equal rate and ideal legacy steady state, ranking reverses at ln(2)/lambda, with exact finite warm correction ln(2−exp(−8 lambda))/lambda.
- **Returning regime:** after .8 units in the reversed environment, the inherited state is not a reset state. Immediate returning requests get 2/8 right but the .25-unit delayed return gets 8/8. Reversal reads that would span the next transition were excluded; these are not overlapping read guarantees.
- **Novel gains:** immediate warm reads get 16/32 right versus 24/32 from cold. Both reach 32/32 by two units. Neither erase-and-prepare nor delaying is free; the cold port is a matched independent test deployment, not a free operation inside one device.

Conventional leaky tracking fully explains the readiness and stale-prior trade. Passive stored current can front-load work when the environment stays aligned, not identify whether the world quietly changed. Faster issuance while wrong is not useful readiness. The test does not infer a future relevance law, invent an estimator, or measure actual device energy.

Run bash run.sh. Python 3 standard library.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `1be05548a19cfefc1dfa12f59d2829e2314bfdd64b22b27186b07fd3e10d07c9`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
