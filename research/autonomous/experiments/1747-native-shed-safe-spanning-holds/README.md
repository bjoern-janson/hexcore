# 1747 · A still-mounted stop can replace a redundant span contact

**Physical proof reuse, not extra motion.** Shave an already passed section from the spanning probe only if its still-mounted real travel bounds, projected into that aperture, lie wholly inside the accepted band. Such a withdrawal removes one local probe contact; it does not remove the physical boundary which made that contact redundant.

| Genuine maintained limit | Old insertions complete | Histories using fewer peak span contacts than full rod | Old shifts actually performed vs matched full rod | False final certificates |
|---|---:|---:|---:|---:|
| Independent actual limits, local containment | 582 | 1,165 | 10,178 (=10,178) | 0 |
| Shared actual drive, individual local bounds only | 777 | 1,211 | 4,722 (=4,722) | 0 |
| Shared actual drive, intersection of physically coupled limits | 777 | 1,871 | 4,722 (=4,722) | 0 |

History counts for lower peak include partially inserted states, not just completed rods. Each family had 4,608 matched physical histories. With real limits retained the reduced strategies agree with the full rod path-by-path on actual positions and insertion completion; no genuinely new old move is claimed. In the shared arm, using the *physically shared* intersection of the stop constraints is what enables the additional elimination. Merely declaring a shared driver for independent sliders is not permitted.

Without real physical stops a printed bounds report fabricates 79 independent and 87 shared false final certificates. Even true historical premises can become false: later opening one real stop yields 39 false final certificates from local shedding in the independent arm; in the shared arm, 12 with individual scope and 66 with the more aggressive physically coupled scope. Keeping the genuine full rod does not create false positives. What was removed was a redundant physical span contact, not the need for a live containment premise. In particular a wider but valid present projection can carry more dependencies which have to be defended later.

**Replay.** Frozen protocol, actual stop and probe motion histories, matched true and false bounds, and independent set-of-reachable-positions validation for reduced holders, changed topology and retained old movements. Run `bash replay.sh` (Python 3).
