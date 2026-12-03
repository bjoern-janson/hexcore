# 160 · Quarantine the use of stale proofs instead of clearing them

Two traffic routes can coexist in the same medium without a global spacing observer or a rear write to invalidate another route's vacancy proofs. The working finite construction does **not** make every proof correct. It makes a stale proof unusable until the part of the track it describes has emptied again.

In all eight frozen cases, the full-prefix quarantine and the targeted clipping baseline guarantee both-route repeated service from the same **91 of 107** physical starting occupancies as the whole-state comparator. This is true both when all tags start at zero and when they start exact. They keep all 107 physically protected. All explored closures completed. Full-prefix quarantine had 1,184 reachable tagged states with stale proofs and zero unsafe transitions. It performs no backward proof clearing. Targeted clipping keeps all proofs valid but writes to the other route's approach. The compared 16 failures of service were also unrecoverable under the supplied whole-state comparator; operational safety does not imply progress.

| Candidate | Unsafe microtransitions | Guaranteed two-route starts, each 107-layout cohort |
| --- | ---: | ---: |
| Symmetric approach-zone access only, no clearing | 482 | 0 |
| Targeted rear clipping, no prefix quarantine | 0 | 91 |
| Quarantine only while the merge node is occupied | 100 | 63 |
| Quarantine for the first (m) shared sites (or the full shared run if shorter) | 0 | 91 |

## Why the simpler gate works, and why one site is too short

When a carrier from A enters the shared segment, any proof it invalidates from B must have described the shared head, so the tag lies in B's last (m) private sites. The mutually exclusive approach zones leave that region empty of B carriers at the instant of crossing. No new carrier can enter a private approach while the first (m) shared sites are occupied. A false tag can be written or copied there, but cannot authorize a move: capped length puts every false supporting path into that quarantined zone. When those shared sites are clear, the affected statements become true again. The same causal argument does not protect a path with another unguarded incoming route or simultaneous, nonatomic permission.

At headway two, keeping the gate closed only while the first shared site is occupied fails. A carrier can move one step deeper, freeing the merge node but leaving an older two-vacancy claim on the alternative approach false. The saved four-event witness includes that late bad hop. Current cached occupancy is not made accurate by waiting one arbitrary tick.

**Cost transfer:** global checks and rear tag revocation are genuinely absent from candidate code, but their job is replaced by local observation of the other approach and (m) common sites, atomic admission, existing route identity, and time/physical exclusion at the join. The guarantee is finite and assumes strong state-edge fairness from study 159; it is not a delay, throughput, route-learning, or arbitrary-topology result. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `6f811562269cda1ef6085b9f62ce7662fb4492c4ffef632b1942d74da1ad1bf0`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
