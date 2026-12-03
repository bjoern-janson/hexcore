# 155 · Opening the medium: gate, revoke, or preserve the proof chain?

This assay isolates the effect of insertion on existing vacancy proofs. Every offered insertion is **already physically safe**, as judged by a separately supplied exact spacing oracle. The study does not implement a local spacing oracle or recruitment.

## Safety and opportunity

The predecessor-zero gate refused all 75 physically safe offered insertions from fully refreshed states. This was not just quiescence. For each of the three headways, an active fair cycle presents an actual safe opening repeatedly while the gate never admits it. This holds both with an independently paused refresh phase and in a fused, always-enabled schedule: refresh first from sites known vacant in that recurring state, then visit all travel bonds. The trace is explicitly recorded and can be replayed as a precomputed fair schedule without a live privileged scheduling observer. An exact external admission check could take those openings, so this is not physical inability to add a carrier.

For each required headway (m), clearing fewer than (m) previous sites left a stale proof in all 25 cases and admitted an unsafe next hop in 16 of them. With no clearing this also provides live insertion failures for (m=2,3) (the rings in study 154 were too small to test them). Clearing all (m) predecessor tags made all 75 insertions immediately safe, as did clipping each previous tag at distance (d) to (d-1). These alternatives match the same oracle and atomic backward reach. In this interface full clearing is the ordinary invalidation baseline, not a discovery of an adaptive rule.

## A surviving condition for composition

A sound certificate need not be consistent with adjacent certificates. The ordinary refresh rule maintains (c_ile 1+c_{i+1}) on adjacent vacancies if the inequality held to begin with. Then a zero at the last vacancy before an insertion site proves earlier claims cannot cross it: any such claim would force a positive immediate predecessor. Unconditionally clearing the preceding (m) vacancies can break that inequality while leaving each physical claim individually true (9 of 25 cases for each of (m=2,3)). Clipping preserves it: the allowable caps decrease by one per site toward the new occupied boundary. This does not reduce worst-case backward reach.

Actual back-to-back tests with no intervening travel show no unsafe second admission: both variants' predecessor-zero gate rejected all 45 physically safe second offers. Do not equate loss of the proof invariant with an observed unsafe second admission. Identifying which admissions are safe under ongoing traffic without assuming the physical oracle or relying on a global sweep remains open.

Run `bash run.sh`. The output contains aggregate counts and concrete state/transition witnesses. Provenance: this follows [study 154](../154-exclusion-local-vacancy/), whose closed-traffic hypothesis is kept intact.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `ce4aad2b5d9c5cd445db8e7f51e7cc08ad6aa81689e6b1cd9f6ee68037133f41`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
