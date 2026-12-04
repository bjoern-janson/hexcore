# 1427 — True zero strain can retire couplings without a learned relevance map

A narrower mechanism than “no motion means unimportant” survives. In 1,027 static scalar spring/resistor models, mark an edge only when its two endpoints are exactly equal during each of two actual independent boundary exercises. This detects 119 removable edges, with no change to the original full terminal response after simultaneous removal. The exact conventional harmonic-coordinate/Schur-complement calculation finds the same set. A bridge can be silent in this experiment without structural redundancy: the dormant branch example becomes essential as soon as its interior end is made an actual new terminal.

| Offered sensing | Edges retired | Models whose old terminal response changed |
|---|---:|---:|
| Two independent exact exercises spanning the boundary | 119 | 0 |
| Twenty identical exact exercises | 1,212 | 804 |
| One correlated diagonal load | 1,208 | 798 |
| Two scaled diagonal loads, physically shorted ports | 1,208 | 798 |
| One finite-grid random exercise | 1,019 | 482 |
| Two independent finite-grid random exercises | 244 | 90 |
| Two independent exercises, 1/8 silence threshold | 334 | 208 |

Each individually active edge can alias under at most 5/25 uniform two-coordinate grid excitations (at most one grid solution per fixed value of a coefficient with nonzero other coefficient). Across a whole unknown network, the union of possibilities is worse: averaging over the frozen fixtures and all uniform draws, a wrong removal exists in 11,887/25,675 single-draw possibilities and 64,691/641,875 double-draw possibilities. The experiment records exact per-edge counts, not a claim that two random draws provide a useful deterministic permission.

Proof for fixed ports: the local endpoint-difference vector is linear in clamped boundary load. If it is identically zero over all boundary degrees of freedom, that spring contributes zero energy and force at the original relaxed solution for every load. After dropping any set of those edges, the same state is still a stationary minimizer of a positive semidefinite energy, so the minimum terminal energy and full terminal response are unchanged. Conversely if any removed edge initially has nonzero strain for an allowed load, evaluating the smaller energy at the old solution is already strictly below the old boundary energy; further relaxation cannot restore it. This does not depend on sequential scheduling or unique displacement in a component that becomes detached. Exact current-based and energy-polarization response checks agree after each hypothetical physical relaxation.

There is no relevance estimator or graph-wide comparison step in the scoped rule, but independent actual boundary forcing, exact local differentiation, protected unchanged anchors, and knowledge that the observed exercises span the allowed loads carry the burden. Two exact exercises still require 2,054 real excitation holds and 15,358 edge read opportunities over this benchmark, plus post-removal relaxation and sustained equilibrium assumptions. Release on current silence before settling is not tested. With a new force applied inside the mirror, removal changes local shape/support even though the same old terminal reactions happen to persist. These are rational equilibrium models; no continuum noise-floor, damped transient duration, or actuator-energy advantage was measured. No new task primitive is inferred.

Replay via bash run.sh. Each record preserves observed node displacements, sacrificed links, original and post-removal terminal response, and exact finite-grid aliases.
