# Paired consolidation 170: an imperfect local model can still be a certified lower bound

At the fixed floor of 95% of initial service, with true body removals:

| Literal split stage | Exact safe | General live G−F certificate | Scope-specific estimate approved |
| --- | ---: | ---: | ---: |
| Retrospective independent feeds, one transfer | 31,395 | 14,632 | **31,395** |
| Retrospective independent feeds, two transfers | 18,292 | 444 | **18,292** |
| Prospective physical bridges, one transfer | 30,288 | 16,842 | **30,270** |
| Prospective physical bridges, two transfers | 18,606 | 712 | **18,506** |

Giving the same present physical readings the independent-feed interpretation identifies the exact old cohort. It is not exact on any of the 62,400 actual bridged removals. The prospective negative control defeats model identification but unexpectedly supplies zero false approvals and zero numerical overestimates. It refuses 18 safe singles and 100 safe pairs at the tight floor. Matched 90 CPU / 120 wall allowances, measured 3.07 and 3.17 wall seconds. Independent actual network current replay verifies 24 retrospective and 11 prospective cases.

## Post-comparison conservative-bound derivation

This explains the prospective pattern; it was not assumed in the frozen comparison. With positive series feeds, let hᵢ=1/Rᵢ and v be the measured old voltage of each rail. The true passive rail equation is Mv=h for a symmetric positive matrix M. The independently calibrated diagonal matrix M₀ with diagonal hᵢ/vᵢ gives **the same current operating point**. In the actual bridged network, each fixed positive inter-rail edge cᵢⱼ contributes to M−M₀ the nonnegative form
`c_ij [sqrt(v_j/v_i) x_i − sqrt(v_i/v_j) x_j]^2`.
Indeed the off-diagonal entries are the negative bridge conductances and the diagonal values follow from (M−M₀)v=0. Thus M−M₀ is positive semidefinite even if the bridge graph was not supplied to the estimator.

Actual donor removal subtracts a known nonnegative diagonal D from *both* matrices. When the inferred post-release attached loads are nonnegative, the calibrated model M₀−D stays positive definite. Inverse quadratic-form order gives
`hᵀ(M−D)^−1h ≤ hᵀ(M₀−D)^−1h`.
Subtracting from the same supply constant Σhᵢ proves the literal new current is at least the calibrated prediction. This proof assumes fixed, reciprocal positive bridges between measured direct feeds, an unchanged known branch constitutive law, exact old readings, and genuine diagonal donor removal. It does not cover moving the bridge during transfer or unmodeled coercive sources. The old ideal feed is a separate (trivial) no-bridge comparator.

The model-derived bound also dominates the generic G−F in these actual identical parallel input-module fixtures, by a simple local effect. A predicted feed-current loss has form old-voltage × predicted-new-voltage × true lost attached conductance. The second voltage is at most 1; each stock unit's lost serial-branch conductance is smaller than the corresponding original module current divided by old voltage. Thus this tightening does not need another probe. It does require a calibrated present voltage/currents and known constitutive class, still not a learned route or a forecast of the future request. No permanent retrospective allocation change.
