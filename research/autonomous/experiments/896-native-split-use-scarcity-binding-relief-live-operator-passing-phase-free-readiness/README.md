# 896 · A good preparation snapshot is not the same as always being ready

Run the actual local medium indefinitely, with no supplied
quiet cutoff, no hidden reset, and future requests allowed
at any actual physical tick. Distinguish the eventual
recurrent duty cycle from a genuine promise of being ready
at every such phase. This includes the boards after the
first two incomplete moves of the real three-slide turn.

With five movement events per subsequent genuine contact:

| Size / process | Mean ready fraction of recurrent physical ticks | Starts eventually ready at every recurrent tick |
|---|---:|---:|
| Five slots / ordinary drift | 75% | 40/60 |
| Five slots / any tested favorable local pass | 100% | 60/60 |
| Six slots / drift | 54% | 0/120 |
| Six slots / alternating one flank | 16/17 | 0/120 |
| Seven slots / drift | 11/30 | 0/280 |
| Seven slots / alternating one flank | 6/7 | 0/280 |

Duty is the exact recurrent proportion averaged equally over
initial board/orientation states, not cherry-picked at a
stop. The results are eventual; the recorded transient
starts can still miss a request before settling. At n=6 and
7, even sampling only at complete decision phases could not
establish an every-phase guarantee in these arms. At n=8
the actual affordance kernel is empty under tested caps.

**Atomic waiting is not a gift.** In the n=7 alternating
arm there are 872 pending-pass ticks across the finite
transient-plus-one-cycle records. Hard interruption at that
actual board can continue in 452, while requiring the
remaining true one or two moves before acting and paying
for them leaves only 100. A free-wait model would credit
524 false positives in addition to those 100. These are counts
of stored start/phase records, not independent boards.
Hard interruption can always voluntarily execute the same paid
suffix, so paid forced deferral cannot improve feasibility
in this noninterfering plant. A real separate physical
interferer would be a different model and can make actual
holds valuable (as in 890).

**What survives.** A stable five-slot family really does
self-organize into a recurrent regime with continual tested
readiness, without request luck. More slots can preserve a
large proportion but not a worst-case guarantee. A
correctly timed stop is not evidence that the stop itself
can be chosen from local information. Next test an actual
local parking signal and price its genuine observation.

Replay all 25 exact mode/size cases with `bash run.sh`.
