# 1748 · A stop can hand the proof to real guards before it leaves

**A physical make-before-break handover is safe, but one handle is not always one contact.** Revisit the successfully certified shortened rods from 1747. When a genuine stop is asked to leave, the probe must hold the apertures whose live safety depended on that stop before the new motion is allowed. A physically mounted fork can seat every necessary contact in one tick. A shared single actuator can seat only one per tick or has to keep the stop closed. No scope change is derived from a later successful move.

| Shared-drive cases after actual completed insertion | Real stop departure at first tick | False certificate at any subsequent prefix | Old movements performed |
|---|---:|---:|---:|
| Unchanged full rod | 777 | 0 | 299 |
| Actual simultaneous replacement fork | 777 | 0 | 299 |
| Serial replacement, old drive physically independent | 674 (all 777 eventually) | 0 | 295 |
| Serial replacement sharing actuator with old motion | 674 (all 777 eventually) | 0 | 265 |
| Maximum one replacement contact | 674 | 0 | 288 |
| Unlock first, then try to insert actual holders | 777 | 69 | 421 |
| True breach bypasses transfer | 777 | 122 | 536 |
| Honestly revoke unsupported certificate on release | 777 | 0 | 536 |

The last comparison earns the same work as a breach only by dropping 172 formerly usable certificates; it does not preserve old knowledge or joint physical state. The original safe fork and original full rod perform the same physical old work. In the shared arm, 605 histories need no new hold, 69 need one, 66 need two and 37 need three under the tested per-aperture restoration rule. In the independent arm, one real opened stop needs at most one contact (209 of 582 openings need it), and an authentic external bypass can still invalidate 62. These counts price the *specific* local restoration policy, not a proof of minimum required contact count in the physically coupled arm.

Physical transfer makes elapsed time and simultaneous pins visible. With the slow first-tick actuator, claiming proof after the old stop already left can be false even if a later inserted guard sounds the same. A conservative explicit revoke is valid but leaves an interval without a certificate; it is not an implemented physical transfer. The narrower motion scope, remaining physical guard stock, and relationship to the actual unlocking lever are essential.

**Replay.** Frozen protocol, pinned 1747 cohort, genuine per-step stop/hold/actor choices and independent reachable-support/enforcement traces. Run `bash replay.sh` (Python 3).
