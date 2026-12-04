# 881 · Individually executable color repairs can be jointly impossible

**Result.** With constrained real vacancy transport, equal inventories and even two actual plans that separately achieve each class's required placement need not compose. On the four-slot line, start `..AB` and request `.BA.`. A can already be exactly where requested. B can really reach its requested slot by moving to `AB..`, but that changes A. Joint success would reverse A and B in the vacancy-deleted word, which no allowed move can do. A true occupied exchange restores the missing capability; an oracle planner without that act does not.

| Graph / vacancies | All same-inventory pairs | Exact vacancy reach | Genuine separate projections pass | Vacancy reach by 2n events |
|---|---:|---:|---:|---:|
| Line / 1 | 148,093 | 6,879 | 6,879 | 6,879 |
| Line / 2 | 586,093 | 41,381 | 52,255 | 41,381 |
| Ring / 1 | 148,093 | 43,189 | 51,463 | 27,871 |
| Ring / 2 | 586,093 | 221,755 | 372,198 | 163,237 |
| Fork / 2 | 586,093 | 63,779 | 79,397 | 62,489 |
| Star / 2 | 586,093 | 586,093 | 586,093 | 586,093 |

Here each projection is made from the same joint physical start, not an imaginary world stripped of the other class. Inventory-only (equivalently, connected-component counts) passes every pair by construction. The strict one-edge mismatch-descent baseline completed only 16,147 of 41,381 reachable line/two-vacancy pairs, exposing real work even when no class order change is needed. The tuple is actual storage, not a local scheme that stores a full map; full-state BFS is a conventional offline reference and its state search is not counted as plant actuation.

**Why.** On a line remove holes. Each slide leaves the ordered token word unchanged. Given the same word, any set of occupied positions is reachable by packing the ordered tokens left and reversing the analogous packing from the target. On a ring the invariant is the cyclic word up to rotations, not the linear word. To realize a cyclic shift with packed tokens and one or more vacancies, shift all tokens one step forward into the first hole, then route the last token around the remaining hole arc to the newly opened first slot. Packing and unpacking along the line completes sufficiency. On a tree with one vacancy, its walk between any two endpoints reduces to the unique path by removing reversible backtracks; the endpoint gives exactly one board. These invariants matched every relevant finite pair. Complete bilateral exchanges on connected graphs restore arbitrary placement (swapping adjacent distinct symbols suffices). The fixture's bilateral arm treats its extra operation as one event, not as measured equal-energy or equal-hardware work.

**Prior work.** This is a colored projection of classical graph-puzzle and pebble-motion problems, not a new general puzzle classification. See [Wilson's graph-puzzle paper (1974)](https://doi.org/10.1016/0095-8956(74)90098-7) and [Kornhauser's MIT thesis (1984)](https://dspace.mit.edu/entities/publication/09a296f1-502e-4a99-b125-bf0ba73aedd1), or the [Kornhauser–Miller–Spirakis FOCS paper](https://www.cs.cmu.edu/~glmiller/Publications/b2hd-KMS84.html). The Hexcore implication is narrower: demonstrated one-class physical repair does not compose simply by running the same optimizer for a second nonfungible class. The missing option may reside in geometry, a genuinely new exchange primitive, or real additional vacancy capacity. No whole-medium adaptation or general directed result follows.

**Replay.** Run `bash run.sh`; frozen inputs and published source/raw checksums are verified, unit tests run, and the 100 standard-library exhaustive fixtures regenerate an identical raw JSON. Raw output contains ordered-pair counts, shortest path histograms and exact witnesses.
