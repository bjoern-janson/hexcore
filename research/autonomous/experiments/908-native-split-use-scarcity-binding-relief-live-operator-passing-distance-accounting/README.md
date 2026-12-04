# 908 · The value of neutral transit disappears when its true substitute costs the same

Separate elapsed operation ticks from actual slot-distance
traveled by material. Every long move covers two positions.
Two paid endpoint contacts still consume two clock ticks
and no movement distance. Distance is a scoped resource
count, not a physical energy measurement.

**Exact.** A rightward neutral jump costing two ticks and
two distances is replaced by two ordinary adjacent slides
of the same material type and same total distance. These
are real intermediate states, but when there is no
interruption or concurrent effect during the stage, the
resulting state and cost are identical. In all four line
sizes the entire dynamic-program *reach table* under each
time/distance cap exactly equals the one-sided control,
not merely the final scores. An unlike jump still changes
order and its leftward-only substitution requires five
events and six units of distance, so matching actual
length does not make them equivalent.

Seven slots at total seven ticks and distance eight:
dense and constitutive order-change both sustain 32
boards, while one-sided and serialized conditional
comparison sustain zero. Reducing the distance cap to six
defeats even dense. Six slots at total nine ticks and
distance eight: a real two-tick unlike return still sustains
32, compared with zero when allowing only neutral returns
or the exact ordinary one-sided baseline. Some material
operations therefore save actual path distance, not just
a step in an accounting abstraction. Across the 120
settings actual varied resources both matter.

**Boundary.** If the plant is exposed during the substitute
between short slides, paid equivalence of endpoints does
not certify equality of every actual intermediate
interaction. That case has a different interface and
is tested next. No claim about energy, extra hardware
latency, or task prediction. Replay via `bash run.sh`.
