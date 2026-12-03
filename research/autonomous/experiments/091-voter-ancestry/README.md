# You can remove source identity for a two-bit parity query, but not just ask if the bits survived

All 32 cells exactly reproduce previous Voter Options raw probability tables for every world. Separating storage from readout explains the center cut's advantage. For the novel case at the first probe:
 
| Exact metric | Mixed | Cut |
|---|---:|---:|
| Physical probability both old sources survive | .011401 | .026511 |
| TV in the unlabeled raw snapshot | .008961 | .024933 |
| Fraction of available TV used by raw snapshot | 78.60% | 94.05% |

At 64 more events, physical survival .001042 vs .009937 and raw fraction 80.65% vs 99.91%. The cut primarily protects physical evidence (about 2.3× and 9.5× at these two deadlines), with a distinct readout benefit. These are factors, not percentage causal shares, and no new hardware cost or universal dominance is established.

**A single global flag saying both old sources survive never improves total variation**, even when true on particular ambiguous raw snapshots. If one or neither survives, the entire observable word has identical distributions under old parity=0 and old parity=1: the only old bit it can contain is independently fair under either. The two distributions already differ only by their contributions from states in which both survive, so labeling that subset adds no absolute likelihood difference.
 
**A generic age mark per position is enough to match full source provenance**, on both the mixed and cut media, without the survival flag. Among the marked old sites, seeing both a 0 and a 1 is an event impossible under parity=0 and attained under parity=1 exactly when both independent old sources survive. The resulting single binary event has TV equal to survival, the oracle ceiling. One cannot know for every run whether a uniform marked pattern with one surviving source proves parity=0. This is a distinction between the two-world average and a run-by-run certificate. The proof holds for copying setups with independent fair bits and latent-independent old-source structure; it does not confer source labels, recover target identity, or make age marks free. No physical design to maintain an age mark without a time reference is demonstrated.
 
For a true both-survive example where flag+raw is not enough, mixed at first probe raw word 1: provenance `[a,u,0,0,0,0,0,v]`, world `(u,v,a,b)=(0,0,1,0)` gives old parity 0, whereas `[u,0,0,0,0,0,0,v]` and world `(1,0,0,0)` gives old parity 1. Both have the same supplied flag. The age mask separates them.

Replay with Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. The unmodified previous model generator is reference_model.py. The independent enumeration tracks all 0/old-u/old-v/fresh-a/fresh-b lineages; all projected binary distributions are checked against the reference under each workload, mode, world and drift. Includes full lineage counts and selected ambiguity witnesses.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `a81d0e9431e95594dd34ef7b0527cfc763b4bfa41637e8bd4f781bd92a1d7c7e`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
