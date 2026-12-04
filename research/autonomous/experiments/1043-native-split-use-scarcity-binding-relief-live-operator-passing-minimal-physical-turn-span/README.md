# A full witnessed circuit is sufficient, but not necessary

On the exact no-passing ring, n−1 true advances in each
direction suffice under finitely many real orientation
switches. A stable opposing role cannot cross those
advances without genuine contact. Every failed segment
must therefore include matching orientation; consecutive
failed reversing segments consume distinct real role
reversals. Below n−1 true advances, a stationary role in an
unvisited part of the ring defeats fixed oscillation.

With physical edge time bounded by D, a span of (n−2)D+1
elapsed ticks, evaluated only on actual completed
advances, guarantees at least n−1 actual advances. One
tick below can be defeated by the same slow legal
crossing schedule repeating on every sweep. At eight
sites and D=2, with one role reversal, seven edge steps
or a 13-tick elapsed span give 43 total; six steps or
12 ticks have a real nonterminating foil. A passing bay
is a different failure. The known genuine size/time
bounds and the physical timer constitute resources;
the claim does not infer a correct span while roaming.
`bash run.sh` verifies and reproduces all 432 cases.
