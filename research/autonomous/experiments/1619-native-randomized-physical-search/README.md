# 1619: The hard work law transfers to weighted swap graphs; the independent-box expectation does not

The no-memory conventional comparator is a game in which the target is fixed before a hidden random draw. Hard work is still the target-wise maximum on each genuine realized trajectory, not its expectation, and the previous histories' average savings are not randomized minimax claims.

For a fixed weighted star with outlet at its center, let c_i be the paid direct swap cost at leaf i and W their sum. The exact minimax expected work is (W²+sum(c_i²))/(2W), the single-target case of [Lidbetter's weighted box search](https://epubs.siam.org/doi/10.1137/120893938). An independent equalizing implementation puts candidates in a fixed cycle and chooses its starting leaf with probability c_i/W. The expected completion difference between consecutive leaves is c_next minus W times the probability of starting at the next leaf, so every target has the same expectation. For the lower bound, a target distribution c_i/W gives the same expected value on every test order.

On general weighted exchange graphs this number remains a lower bound when c_i are actual initial shortest distances. For every endpoint in the realized test order, the cumulative work before reaching it is at least the sum of those initial distances for candidates tested so far (1609's potential argument). The lower-bound weighted target distribution therefore gives the same inequality, even if a candidate's motion interferes with another's. But equalizing feasible orders is not always possible at the bound.

| Genuine geometry | Hard work | Independent-box lower bound | Exact fixed-target minimax expected work |
| --- | ---: | ---: | ---: |
| Weighted star (1,1,7,13) | 22 | 16 | 16 |
| Small unit line (two candidates) | 3 | 7/3 | 5/2 |
| Three-candidate unit line | 6 | 25/6 | 9/2 |
| Held-out weighted tree | 21 | 283/21 | 1082/77 |

In the smallest line, testing the nearer candidate first costs 1 for that candidate and 3 for the farther. Testing the farther first costs 2 for it but pushes the nearer one back, making its eventual completion cost 4. A 50/50 hidden mixture gives 5/2 for both. The exact bound for independent boxes is too optimistic without any change in given information. Letting the target selector see the planned seed before choosing restores the hard value, 3. In the actual intended task, a hard deadline cannot be replaced by an expected work comparison.

Eleven finite graphs tested; both physical stars were tight, while every tested nonstar candidate family displayed a strict gap. That is not a classification of all nonstars. The exact general algorithm deletes state-revisiting loops on the single common negative branch and retains only Pareto-undominated physical traversals, with elapsed work and every completed arrival accounted. A weighted target certificate lower-bounds all remaining feasible policies; explicit rational mixtures attain the finite value. The checker verifies certificates and physical trajectories with only Python's standard library. The reproducibility entry point additionally uses SciPy/HiGHS to propose the finite-game weights, which are validated exactly with rational arithmetic before accepting results. No general new theory of probability or literature priority is claimed.
