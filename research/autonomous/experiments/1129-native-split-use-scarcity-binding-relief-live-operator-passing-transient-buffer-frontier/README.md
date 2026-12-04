# 1129 · Tiny real buffers enlarge paced feasibility, but recovery losses dominate

For 1,356 physically synchronized strokes that need energy within the
act, a strongly paced exact controller reaches 189 with no storage,
357 with a quarter unit, 946 with a half or one unit, and all 1,356
with three units at ideal recovery. A simple local rule and rigid
synchrony match each other here, but improve only 111 at one quarter,
634 at one half and 790 at one. Thus small storage can reduce the
burden on controlling some strokes, not replace precise pacing
everywhere. The raw `quarter-removes-control-burden` flag denotes
new exact reach, not proof that local control solves those cases.

With 20% dissipation, a half unit is enough to hit the exact maximum
550; making storage arbitrarily larger doesn't recover the other
806. Segment minima, releases and withdrawals are checked with
exact fractions and no pre-funded reserve. Buffer capacity, the
right to move at a particular rate, and recovery efficiency remain
separate physical requirements.
