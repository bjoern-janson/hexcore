# Physical dwell makes ordinary unheld service live, at a real clock cost

An actual minimum two-tick gap between role moves removes
the old offer/advance livelock on the no-passing line. At
eight outlets the plain control completes by 16 ticks; a
genuinely fused contact needs 9 and a real pinned transfer
needs 10. A separate unheld conditional transfer can take
24 (one tick) or 53 (two ticks) with that same physical
dwell; a three-tick service delay still admits a cycle.
Changing spacing or paid reaction timing changes liveness
and cost without any controller estimating the role's clock.

Every legal initial residual phase is included. An actual
bypass defeats the line effect. The physical dwell assumption
is not a free timing controller; it removes environmental
trajectories. The real contact still provides the smaller
clock. Use `bash run.sh` for full reproducible traces.
