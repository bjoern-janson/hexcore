# Hexcore passive adaptability v1 + v1b

**A matching environmental contact need only earn one veto against displacement.** Repeated contacts protect recurring records, despite supplying neither the facts nor the score. No elapsed clock, global order, estimator, controller, or learning objective is used. This is a finite existence witness for passive memory organization, not a demonstration of emergent operators or task-independent adaptability.

## Mechanisms eliminated

- **No persistent state** stores no known options. Random eviction, FIFO, uniform exponential aging and contact-dependent aging are distinct predeclared arms, with exact inputs and capacity. The random arm uses random replacement on admission rather than a reservoir sample over the full history.
- **An exponential clock added nothing to the contact-recency rule on the main streams.** Local decay and touch-LRU had identical retained sets in all **4,608** paired checkpoints (128 seeds × 4 regimes × 3 budgets × 3 checkpoints). The no-contact uniform-age arm and FIFO also tied on their stream checkpoints. The 128-tick silence control distinguished them: the exponential model forgot all eight records, while ordinary touch-LRU kept all eight. Dropping the clock preserves the tested online effect, not all behavior. The exact implemented age is dyadic, unmaterialized, and matters only via order and cutoff.
- **A global order and real-time clock are unnecessary for a narrower marginal-retention effect.** The one-bit rule installs the bit on matching contact, then spends it the first time a different observation competes for the same slot. Compare with sham (contact not allowed to install the bit) and wrong identity. All execute the same C function, using eight two-byte records, one addressed record read and write and one hash per event, with no mutable index or off-book controller. Readout and instrumentation are external. These are matched memory and explicit operation counts; not measured CPU-cycle equality.

## Main endpoint, 8 records / 32 bytes

Percentage of questions exactly recoverable. With balanced independent bits, expected accuracy = 50% + half of this number. Pure guessing is explicitly not credited as exact recovery.

| Arm | Stable | Reversing | Recurring | Novel XOR |
|---|---:|---:|---:|---:|
| No memory | 0.00 | 0.00 | 0.00 | 0.00 |
| Random replacement | 17.14 | 16.06 | 17.14 | 1.86 |
| FIFO | 17.38 | 16.46 | 17.38 | 1.66 |
| Uniform age | 17.38 | 16.46 | 17.38 | 1.66 |
| Contact-dependent age | 19.78 | 18.85 | 19.78 | 1.66 |
| Touch-LRU, no expiry | 19.78 | 18.85 | 19.78 | 1.66 |
| One-slot clocked race | 25.59 | 22.31 | 24.95 | 2.05 |
| Clocked race with renewal disabled | 17.72 | 15.62 | 17.72 | 1.27 |
| Direct-map overwrite | 16.89 | 16.60 | 16.89 | 2.15 |
| Capacity-matched lookahead oracle | 50.00 | 50.00 | 50.00 | 50.00 |

The primary clocked aging upgrade did not meet its defeat rule. It averaged under two points over the best simpler non-contact arm, and deleting the cutoff was exactly behavior-equivalent on these streams. The clocked race used 768 record reads per 768 events, vs 6,144 for the scanning contact age arm; its no-renew comparison could skip contacts and so does not by itself match work. The separate one-bit experiment matches explicit work. All operation splits and all budgets are included. In the main protocol, the endpoint is the declared economic decision point; summary code also reports an aggregate over both post-fork checkpoints. Under endpoint-only calculation the defeat conclusion is unchanged. All memory ages are capped to the experiment clock range.

## Mechanism-elimination follow-up, 8 records / 16 bytes, fresh seed set

| Arm | Stable | Reversing | Recurring | Novel XOR |
|---|---:|---:|---:|---:|
| Correct one-bit contact link | 22.02 | 19.82 | 21.83 | 1.95 |
| Same footprint/work, causal link removed | 17.48 | 15.43 | 17.48 | 1.76 |
| Contacts aimed at wrong identity | 14.11 | 14.99 | 14.16 | 1.46 |

Stable +4.54 points versus sham (paired descriptive 95% interval +3.61 to +5.57) passed the frozen follow-up threshold. Reversing and recurring improved after the input changed, not before. The separate novel-XOR contrast vs sham was only +0.20 points (interval −0.59 to +0.98); oracle recovered 50%. New D facts and their pairings had never appeared in the common prefix. XOR was supplied to the evaluator, not constructed by the system. These are tests of transfer to a held-out relation in the same engineered family, not organic discovery of a task or new computation.

**Option preservation is not forecasting.** All one-bit arms still occupied eight slots just before the fork. The active bit shifted the inventory toward A: 3.73 remembered A options versus 2.83 in sham. It kept only 2.07 B options versus 2.48 in sham, and zero unseen D facts. It could not tell which identical-history branch was about to become real. Its forte is changing what persists after contact patterns change, not carrying more unrelated options or picking a future target in advance.

## Reproduction

The same new seeds were used across all worlds and paired arms, 128 in the main assay and 128 independent in the ablation, 512 full scenario trajectories each. First assays generated 50,688 rows, second 4,608. Snapshot capacities, disclosed bits, oracle bounds, and full-prefix equality are asserted on all applicable trials. No external datasets or packages. Tested with Python 3.12 and Debian GCC 14.2.0. No repository modifications. Baseline project's separate negative result remains preserved in Hexcore-Retention-Audit-v1.zip.

From this directory:
```sh
bash replay.sh
```
The replay recompiles both shared libraries, validates freeze and source hashes, runs mechanism tests, recomputes both raw result sets and analyses and checks byte equality. PROTOCOL.md and ABLATION.md specify the separate design freezes. The raw CSVs preserve per-seed bit masks, scores and traffic. POLICY.md and POLICY.json give the contingent control condition and exact small witnesses. MECHANISM.md derives the stationary result for one slot and states the narrow minimality proof. No novelty claims for the decision-theory recursion, exponential decay, recency or local replacement algorithms.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `65343833a644a3485e04a57da656837d9b97a60b4613f0380e83938bbf4a67ee`. Extract and run `bash replay.sh` in the contained study directory. The clean publication replay passed. Only private workstation paths in unsealed transcripts were replaced; see PUBLICATION.md in the archive.
