# A blind toggle does not cross the comparison cut
All 8 assignments under each of 2 laws, 126 cells, 4,606 deterministic schemes. No seed or fitting. Exact Bayes decoder and exhaustive encoder/policy against sham, fixed intervention and co-located comparators.

| Missing or split measurement | Intervention / channel | Best total variation |
|---|---|---:|
| B split, C before/after together | one absolute write; no B or B too late | 1/2 |
| B split, C before/after together | one absolute write; early bit | 1 |
| B missing, C before/after together | forced blind toggle | 1 |
| C before/after split | forced blind toggle; no channel | 0 |
| C before/after split | forced blind toggle; one even-late bit | 1 |
| C before/after split | public toggle vs skip; no explicit channel | 1/2 |
| C before/after split | public, physically identical toggle labels | 1 |
| C before/after split | same toggle labels hidden | 0 |
| Both B and pre-C at actuator; post-C remote | two possible absolute writes; no message | 1/2 (even with public commands) |

Why: with early B the presumed responsive law implies U = B XOR pre-C, so set the opposite; the insensitive law never moves. Conditional on pre-C but not early B, a reset yields a fair post-C under the responsive law and reproduces pre-C under the insensitive law, so late B can label branch outcomes but cannot undo the branch where no flip occurred. With a fixed toggle and no comparison link, post-C is fair under both laws despite the true parity of pre/post distinguishing them exactly. An explicit late bit sends pre-C. An observable alias can encode the same bit without paying for a separate time slot, but does not remove a one-bit communication requirement. Toggle vs skip is not a free alias: any subset that skips is observationally identical; sending information via branch choice can eliminate signal on that branch. With hidden toggle/skip, its optimum 1/2 reveals pre-C information through its physical effect under law 0 (not a true no-causal-channel case). Adding B to the actuator's local pre-C still cannot achieve TV 1 on one absolute write without moving comparison information: both values of V can occur for every given command/post under the insensitive law whenever the command occurs; branch overlap cannot be avoided across both laws. The enumerator supplies independent exact witnesses.

Interpretation: moving the sensor is sometimes avoidable; moving the temporal comparison across a spatial boundary is not free. Supplying an observable label is adding a channel, not emergent communication. All clocks, bit observations, actuator semantics and laws are fixed toy assumptions. Explicit messages and control labels are not assumed equal physical cost. No general result for unknown laws.
 
Replay: Bash and Python 3 standard library: verify the sealed files via `sha256sum -c MANIFEST.sha256`, then `bash run.sh`, then rerun the hash check. results.json includes all cell maxima and Bayes transcripts; schemes.jsonl includes every enumerated encoder/policy score.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `2fb4c228304c634a365898e54aa33c292dc4bd8cd5bdefa7284818ba7b9a9626`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
