# Study 1519: exact observation work with bounded drift and obstruction

With k equally addressable relative gate faces, at most S genuine unknown phase changes, and at most B independently blocked otherwise-matching contacts, the sharp worst-case budget is

```
paid probes = k(B+1) + (k−1)S
```

Add one real terminal dispatch to this assay. The claim is for a physically present fixed-sign body versus genuine absence. No observation prior to a true match identifies why a particular denial occurred. A fixed cyclic scan is optimal under those assumptions, not a general optimal route rule.

**Why sufficient.** A constant-phase run of L consecutive contacts in a cyclic scan yields at least floor(L/k) matches. At most S changes make at most S+1 runs. If the total contact count reaches the displayed threshold, even losing k−1 potential contacts to rounding in each run leaves at least B+1 matches; not all can be blocked.

**Why necessary.** On the all-denied branch, even an adaptive policy has one definite sequence of contacts. The adversary can spend S runs of at most k−1 contacts in phases not tested by their respective run, then use a phase matching at most B times over the remaining k(B+1)−1 or fewer contacts. That requires at most S changes and B genuine blocks. A present body then has the same observed transcript as absence. This is a whole-branch work lower bound, not a worst expected latency.

Independent exact search confirms all 27 small optimal cases; minimum-match dynamic programming checks both sides of 150 wider cyclic boundaries. For example, three faces, one unknown relative slip and one independent obstruction require 8 probes and a final dispatch. Unequal route costs invalidate the probe-only optimality comparison: for four phases with one slip and one block, 11 contact attempts suffice without travel, but the cheapest weighted cycle schedule pays 20 movement/contact work plus dispatch and actually uses 14 probes. The asymmetric directed counterpart takes 23 work plus dispatch; with unreachable physical faces the true absence certificate is impossible. A calibrated actual same-tick phase read changes the resource model and can do 2(B+1) steps before dispatch by aligning each attempt. In an unboundedly changing unanchored phase, a present body can evade every finite schedule; a fixed drift allowance or real attachment is substantive, not bookkeeping.

No claim of a new general dynamic-search method, calibrated hardware or learned predictor is made. The bound identifies exactly when holding the same pivot eliminates a term in the observation budget and when the cost reappears in motion, scope, physical routing or paid sensing.

Reproduce with Python 3, xz, and Bash using `bash run.sh`.
