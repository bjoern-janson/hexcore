# Two plain excitations can write direction, if one is locally timed

Start the guarded three-state ring entirely at rest. The external impulse only raises 0 to 1; it cannot force the refractory state or assign direction. The first fixed pulse leaves winding zero. The internal rule conserves winding, so no amount of passive waiting can write direction from only that pulse. A second 0→1 pulse can set orientation after internal interactions develop an appropriate phase contrast. The shortest possible waiting history is 10 serial events at n=5 and 11 at n=6–8, even with arbitrary electrode choice. There is also a witness with a single fixed electrode for either direction at each size. A shortest witness is not a robust schedule.

At a resting electrode, if its left neighbor is refractory (2) and its right neighbor is not, the pulse changes winding by +1; the mirror gives −1. With both neighbors refractory the two contributions cancel, and no trigger is issued. This uses only the ordered local triplet, not the global winding. Once the positive trigger occurs, the write is certain and waiting instead cannot improve that realization. The local rule therefore matches the best full-map oracle at a fixed electrode, with the same one remaining pulse. Internal updates after the impulse preserve it, so early triggering is optimal for the supplied budget. The trigger hard-codes an intended orientation via edge labels; it is not spontaneous selection.

Exact n=6, target +1, maximum wait of 64 random single-site events:
 
| Allowed positions | Best blind prechosen pulse | First qualifying local trigger |
|---|---:|---:|
| One electrode | .121384 | .363199 |
| Two adjacent electrodes | .121384 | .554545 |
| Every electrode | .134819 | .999274 |

The every-position column uses availability across all allowed locations, a larger action and sensing budget. n=7 single electrode reaches .372828 by 64, versus .141118 blind. A finite wait does not guarantee a qualifying event. If the driver observes only reflection-symmetric information and acts at site 0, symmetry forces its two direction odds to be equal, whether it uses a timer, internal policy, or randomization. Access to an oriented local triplet is a resource, not supplied by an unlabeled site. No additional storage is installed in each medium cell; persistent ability to issue a fresh pulse and its budget are external. Basin, reachability, timely success and readout are separate.

Replay: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. All 24 shortest paths reconstructed, direct backward DP confirmed six main conditional success probabilities, history.jsonl has exact hazard and blind-fixed scores at every deadline through 64. No claimed physical implementation.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `1e91f26a5ce2eddaabafc525e2105e3b2ac8f4b0798ba864b59502b2221bd2be`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
