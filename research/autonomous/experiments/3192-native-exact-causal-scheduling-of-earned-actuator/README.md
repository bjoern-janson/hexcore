# Study 3192 — Exact scheduling does not erase the seat advantage

Optimizing over all legal waits, concurrent starts, and slower/faster dispatch choices did not allow the old installation control to recover the result. The exact causal calculation branches only on released jobs and their visible deadlines/bays; it chooses a single shared action for each indistinguishable cohort. The offline column may knowingly prepare for an unannounced future but may never start that actual job before release.

| Physical arm | Best frozen dispatcher | Exact causal | Offline upper |
|---|---:|---:|---:|
| Integrated seat / equal ordinary latch | 248 | 274 | 308 |
| Bare / truthful but cut | 24 | 24 | 24 |
| Same loose cam, +1-tick paid install | 136 | 140 | 166 |
| Same plus legal proactive paid install | 136 | 144 | 166 |
| Paid separate cam, either symmetric fixed preset | 274 | 289 | 289 |

All counts are histories with four real on-time contracts out of 864. Even clairvoyant separate installation cannot match causal integrated seating on this clock. When Old1, Old2 and both new jobs use the same bay under tight start, a physical trace completing at 3, 5, 9 and 13 works with the integrated seat; even offline bare cannot meet that case. The extra fixed cam is a price/material alternative, not a simulator of the physical seat. The integrated arm remains identical to ordinary matched mounting; this is evidence under known geometry of where a genuine motion saving comes from, not a novel control claim.

The population DP is exact for the frozen finite model. A separate forward-wave implementation verified offline feasibility of 32 predesignated cases and exact causality on eight reduced two-world cohorts for each arm. It did not independently optimize the entire 864-history population.
