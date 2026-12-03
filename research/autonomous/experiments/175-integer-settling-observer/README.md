# 175 · One bit of telemetry can need every bond, and a quiet sweep can report the wrong thing

The guarded path carries a single flag telling whether any selected bond had a strictly dissipative move during a complete sweep. The first unflagged sweep triggers a read. This uses no charge-vector observer and does not assume the eventual answer.

Across the 27 finite families, an exact settling certificate needs anywhere from zero to all bonds monitored, depending on actual reachable states. Seven of the nine five-site families require all four. In two others the two end bonds suffice. Combining the event returns into one bit does **not** make its physical observation support local. A report-only task can be easier: in the four-site, five-pulse, two-unit family, monitoring the middle bond and reading one sweep later is sufficient for the correct terminal report, while a genuine settling claim needs two appropriately placed sensors. Some histories have the right eventual output before all their degrees of freedom have relaxed.

Even monitoring **every** strict bond does not always make the first quiet sweep's weak output correct. In an exact case, ((1,0,2,2)) makes one neutral swap and becomes ((0,1,2,2)). The sweep had no strict event, and it settles at an inert plateau. Its activity bit is therefore an early false positive. A separate complete read sweep makes the full-monitor rule sound in every declared family. Seventeen families allow same-sweep read with full monitoring, ten do not.

The full-monitor repeated rule's worst sample is one sweep later than an ideal direct plateau observer in every declared family; its maximum measured latency is 14 sweeps, versus the conservative 411-sweep mass-only bound including a sample. It trades a tighter unknown-state deadline for actual distributed dissipation observation and a boundary at which the flag clears. All claims retain the given final input and complete opportunities. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `ce0e94070690092fe7ff097aa71b80133888c9f0c5dc6c39c7ed8f59ba527428`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
