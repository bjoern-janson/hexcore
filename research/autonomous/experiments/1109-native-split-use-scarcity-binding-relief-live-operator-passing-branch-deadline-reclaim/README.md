# 1109 · A fixed timer matches worst-case absolute time, not every branch's deadline

For one held body, earliest cleared ingress is at r+1, where r is its
real removal tick. A single old job [a,d] requires max(a,r+1)<=d. For
the fixed timer, any world with a<=r imposes k>=r+1 and every world
imposes k<=d. The intersection test matched exact exhaustive policy
search on 856 single-job families; a separate earliest-deadline
implementation matched all 888 including two-job families.

Actual return and pressure-gated intake beat every frozen timer in 35
single-job and four two-job families. All 39 differences vanished when
individual deadlines were replaced by one common last deadline. No
such gain survived Cartesian recombination of return and demand in
this family: if every request schedule also has to work with the
latest possible return, waiting until just past that return is already
safe and meets every deadline that the same shared plant could meet.
An independent route takes additional topology and wins even where
physical shared ingress is impossible. The 39 cases establish useful
contingency, not prediction of genuinely unrelated future urgency.
