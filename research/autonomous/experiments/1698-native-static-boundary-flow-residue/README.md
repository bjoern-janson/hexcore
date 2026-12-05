# The ordinary live readings can certify the service floor without any diagnostic probe

With fixed unit-voltage terminals in a passive resistor network, measure the actual total current G and the sum F of positive currents entering the proposed removal across its active boundary. Whatever routes reconfigure afterward, the residual conductance is at least **max(0, G−F)**. Exact residual inference is unnecessary when that lower value already meets the service threshold. There is no tunable probe level, route record, trial break, or need for a known pole margin in this decision rule.

| Positive floor decisions | Exact after removal | Certified from the ordinary live reading |
| --- | ---: | ---: |
| Weighted held-out grids, single actual lift | 4,972 | **4,972** |
| Weighted held-out grids, ordered two-lift actions | 12,928 | **12,928** |
| Small four-node exhaustive control, single removal | 1,104 | **1,080** |
| Small four-node control, both interior sites | 448 | **448** |

No false safe approval occurred. In the weighted settings all certified positives also survive the stated worst per-channel measurement allowance of 1/1000; this is a finite fixture property, not general precision immunity. The old unit grid has no initial operating points at this absolute floor. In the small joint control, treating two separately certified releases as safe together makes **40** false approvals; the shared set boundary prevents this. Counting each site inward flow separately is safe but double-counts interior traffic, missing two otherwise certified joint cases.

## Why the existing readings suffice

Let U be old steady voltage and W the new steady voltage. Extend W to the removed interior set with one common constant. The sum of mixed edge energies (c_e \Delta U_e\Delta W_e) over old edges is G because U is harmonic. The same sum over remaining edges equals the new conductance because W is harmonic. Removed edges internal to the set disappear from the difference because their extended W drop is zero. On boundary edges, orient the old current into the set; its signed sum is zero by old conservation, so the common interior W value cancels. The remaining loss is **sum of old signed inward currents times their new outside voltages**. Those voltages lie in [0,1], which bounds the loss by the old positive sum F.

A single occupied series path carrying F in parallel with a genuine bypass of conductance G−F attains equality. Thus no universally better lower bound is available from just those two exact aggregate readings. A retained conservative miss has G=13/11 and F=8/11, giving 5/11 while actual residual is 1/2. Such cases are unknown to the cheap test and remain candidates for safe active probing. Exact graph composition and mixed-current identity are checked over all enumerated fixtures, with independent star–mesh reproduction of 190 representative physical networks. A research-review pass suggested reusing these archived readings; the expanded weighted and joint tests here independently verify that lead. No actual electrical transient is modeled. `bash replay.sh` preserves the replay.
