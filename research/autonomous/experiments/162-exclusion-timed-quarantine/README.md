# 162 · Eventual equivalence does not predict deadline cost

The two mechanisms that matched in eventual liveness in study 160 are tested here on the ordered task "A crosses, then B crosses." This is a deadline on controllable productive events, not elapsed hardware time. The exact oracle pays one per hop and nothing for full-state sensing; it is an optimistic lower bound.

In **both** zero and saturated tag cohorts, all arms can serve exactly 72 of 91 starting layouts eventually. At an eight-event deadline, the oracle can serve 41. With zero initial tags both tagged mechanisms serve just one by then. With exact initial tags, the clipping mechanism serves eight and the quarantine mechanism eleven when their extra operation costs are granted free.

### Charge the actual interface

Out of the 72 matched serviceable layouts:

| Tag state and charge | Clipping faster | Quarantine faster | Tied |
| --- | ---: | ---: | ---: |
| Zero tags, no extra charge | 0 | 2 | 70 |
| Exact tags, no extra charge | 0 | 52 | 20 |
| Zero tags, one extra unit for each changed remote tag or examined quarantine permit | 71 | 0 | 1 |
| Exact tags, same one-unit charges | 20 | 28 | 24 |

Blank initial tags often need no remote clipping at the relevant time. Near a live merge with already accurate tags, clipping can discard useful evidence and require refresh; withholding access can preserve what will become true again. The result reverses if checking the quarantine condition is costly enough. Within the ten matched post-A fixtures (the initial crossing's cost excluded), free quarantine is faster in all ten; with a two-unit charge on each relevant operation, clipping is faster in seven, quarantine in one, with two ties.

No productive-only cycle with a goal exit was found. All tested cohorts nonetheless have a nonproductive-end option from every initial layout if the actions are poorly chosen, including layouts that a best policy can serve. Do not equate any finite best cost to a worst-case fair-scheduling deadline, or model-granted extra observation cost to hardware. All event graphs and weights, per-layout schedules and the independent forward shortest-path cross-check are reproducible with `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `3111503538cfaae40d9b9ee44eda9daa3bcc7227b713b5cd8497a242ec360280`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
