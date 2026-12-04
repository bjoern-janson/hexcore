# A real emergency withdrawal is enough without forecasting, when it is reliable

Under instantaneous old-service deadlines, capture-first without
withdrawal guarantees 287/2,679 schedules. A local rule parks on
arrival when empty, pays old demand from exposed stock when
possible, and otherwise withdraws the actual pocket. That rule
matches the exact schedule-aware controller at 677/2,679.

The equality is not just fitted. Condition on a comparator
that has met every old deadline so far. The local rule always
has its pocket filled whenever it has any stock. It holds at
least the comparator's total stock initially and after any
arrival. If both have equal stock at a drain, it cannot lose
when the comparator would lose less; more than one actual
unit forces an exposed unit in both. If it has more stock,
one drain cannot reverse the order. At a request the local
rule can spend a unit whenever the comparator can, with equal
one-unit cost. Thus it preserves the dominance until the end,
when a paid schedule with any remaining stock yields a real
new option via the pocket.

Real loss of the pocket on its return invalidates that proof.
Across 6,468 loss-window cases the local rule succeeds in 734,
versus 1,133 for exact advance choice. Smallest witness U-D-U:
if the first request kills a pocket withdrawal, the exact
controller leaves the first unit exposed, then parks the second.
The stateful predictor was not needed in the reliable case;
protected storage, the truthful actual demand, same-epoch
withdrawal, and the lossless return were needed.

Run `bash run.sh` inside the bundle to verify the counts and witnesses.
