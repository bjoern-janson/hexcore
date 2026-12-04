# 1422 — A stationary return need not preserve labels to invert an actual move

A single two-port loop with forward map F and unknown return map G can physically implement F⁻¹ on the same offered token, even when G has no known relation to F. Start at the right with input x and stop at the first left arrival y where testing the trained forward map would return x. Then y is exactly F⁻¹(x). If F and G are stationary permutations on n labels, the right-side orbit of F∘G returns to x in k≤n actual rounds. This takes 2k−1 moves leaving the token on the left, and k nondestructive forward-image checks. An independent ordinary table-backed comparison matches path for path under the same observations and actions. This is application of ordinary finite-permutation cycle structure, not novel group theory, blind learning, or an advantage over that baseline.

| S4 (2,304 offered token instances) | Correct | Worst moves | Mean moves | Mean additional checks |
|---|---:|---:|---:|---:|
| Assume the return is the inverse | 576 | 1 | 1 | 0 |
| Blind fixed count, all unknown permutations | 2,304 | 23 | 23 | 0 |
| Exact scoped nondestructive prospective contact | 2,304 | 7 | 4 | 2.5 |
| Same-hardware ordinary prospective comparison | 2,304 | 7 | 4 | 2.5 |
| Destructive test and real replay, counting observed orbit | 2,304 | 15 | 9 | 0 additional (comparison during forward stroke) |
| Truthful but coarse parity contact | 1,152 | 5 | 7/3 | 5/3 |
| No return | 0 | 0 | 0 | 0 |

If each external prospective check costs a tick and constructive moves cost one, worst contact time is 11, not 7; exact contact gets 1,728 on budget 9 instead of 2,304 when time is measured only in moves. Destructive checking really carries the payload back to the right, tracks the orbit length, and pays an additional orbit before capturing its predecessor. Tight blind length is 23 moves: at the k-th left visit the next right state would be (F∘G)^k(x), and 1-, 2-, 3- and 4-cycles all exist, so the first universal k is lcm(1,2,3,4)=12. A deadline counter or equivalent physical circuit still has to implement that wait; it was not free.

The proposal removes calibration of G, not return hardware, the reference, or accurate local tests. One actual moving token and one retained offered reference (n distinctions, 2 logical bits at S4; no duplicate movable token) are sufficient with prospective contact. The forward fixture must support the prospective test without rewriting the movable token; ordinary code supplies its trained lookup table. Destructive replay also uses a learned traversal count and a replay counter (n productive values each and a pre-lock phase); the no-probe fixed program spends counter/route length rather than contact access. These are scoped logical resources, not material estimates. Time/topology/actuation costs remain physical requirements in the model. Distinct outcomes aliased by parity cause half the jobs to be wrongly released.

Of 22,272 exhaustive nonbijective return cases, 11,328 can reach the right predecessor; of 52,992 cases where the true return switches once after the first actual return, 32,256 can. Contact captures every reachable one in the stated cases and never falsely releases; it cannot fix lack of reach. In this experiment a reported 'first' is the real first left capture, not the moment of recognizing a forward output after leaving. The scope was one return switch only, not arbitrary drift or an ability to preserve the orbit under arbitrary damage.

Run `bash run.sh`. Raw rows include physical left arrivals of the same token; the known intervening right map reconstructs every unlisted right arrival, and genuine comparison receipts are explicit.
