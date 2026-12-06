# 2638 · A truthful surviving bit is more useful if its origin still means something

Start with the three real old coordinate providers of Study 2637. One true value survives. For full ordered recovery, the exact number of retained data states depends on what that value physically identifies:

| Side report interface, known polarity | Minimum retained states |
|---|---:|
| Each source has a truly identifiable port | 4 |
| A and B share a port; C remains distinct | 6 |
| Any source, one anonymous value | 7 |
| No valid value, or unobserved polarity even with true name | 8 |

With an anonymous route, 000 and 111 have disjoint possible report values and may share one encoding. The six other histories each admit both observed values, so none can share with any distinct state; seven is necessary and attainable. A/B grouping retains more real interpretation but not the missing single-source identity. An independently supplied actual polarity tag restores the appropriate named/grouped guarantee only if observed. Giving a truthful source tag one tick after the value moves the effective need from four to seven when the deadline permits the value but not the tag. Keeping a larger separate record can trade its real standing cost against delay; total parity alone doesn't need identity because its requested quotient is smaller.

Conventional zero-error coding matches the bounds; the notion of independent inputs must include an actually observable interpretation. Neither a real value nor the public nominal address is by itself enough to recover source labels. This is a finite data-state count, not a claim that six or seven symbolic states equal that many physical bits. Run `./replay.sh`: 17,280 matched actual-report/timing/state cases independently solved, with explicit lower bounds.
