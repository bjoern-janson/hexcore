# Fairness is not necessary for private action timing

For any fixed offer probability p strictly between 0 and 1,
the true worst-case completion-time distribution on the
no-passing line is already attained by a stationary role
at the last outlet. It takes n−1 geometric advances with
success probability 1−p, then a geometric offer with
probability p. Exclude the one actual initial pickup tick
when using that distribution.

To see why moving cannot make this worse, induct on the
remaining deadline. Before the last outlet, if the role
is not adjacent, the probabilities of genuine advance and
waiting equal the far-end recurrence. If it is adjacent,
offering delivers immediately. Conditional on the far-end
route not yet finishing, its per-tick completion probability
cannot exceed p: it needs the last genuine advance to be
done before an offer can work. Immediate adjacency therefore
cannot increase the survivor probability beyond the far-end
route. Stationary far-end placement realizes the bound.

Worst expected cost after pickup is (n−1)/(1−p)+1/p,
best at p=1/(1+sqrt(n−1)). The shortest feasible deadline
instead favors p=1/n. Across all tested finite deadlines and
rational biases the exact physical adversary matches the
stationary distribution. A real bypass defeats the result;
a physical fused contact remains quicker and guaranteed.
This is no forecast about the live role: the useful bias
depends on geometry and the clock objective. `bash run.sh`
reproduces the exact probabilities.
