# 2216 · Small retained codes stand by only as long as real side information does

One fixed code is chosen before the requested coordinate or any environmental loss is known. Across every four-bit word and all frozen contexts, independent exact search gives the following minimum persistent bits:

| Request family | Zero actual reads | At most one actual read | At most two actual reads |
| --- | ---: | ---: | ---: |
| Single bit, both candidate neighbors present | 4 | 2 | 2 |
| Single bit, either neighbor may genuinely be absent | 4 | 3 | 3 |
| Adjacent pair, both complements present | 4 | 3 | 2 |
| Adjacent pair, either complement may genuinely be absent | 4 | 3 | 3 |

The exact nonlinear color counts are 4, 8 or 16, and ordinary linear encoders attain them all. Uncoded retention of a subset needs four bits in every arm. One useful explicit encoder keeps x0⊕x2 and x1⊕x3: for a single-bit demand it reads a real opposite coordinate, then decodes; executing any operation solely on metadata cannot replace that read. Three parities x0⊕x1, x0⊕x2, x0⊕x3 retain all relative information and let any honestly available coordinate determine the remaining bits, with one query. Under the fixed two-bit intact pair code identity, losing either environmental coordinate leaves **zero of eight** pair-loss contexts uniformly decodable, although the intact pair demands were all decoded. The guarantee depends on actual side information, not which coordinate a predictor thinks will matter.

For one fixed minimum-size codec chosen deterministically by the depth-two search, early stopping consumes 96 actual reads over 64 single-bit query/word cases, rather than a blanket 128. A matched ordinary linear codec with the same storage already uses 64, so that early-stopping improvement is no distinct mechanism and does not beat the conventional baseline. The count verifies the selected decoder, not a population model or an estimate of real query traffic.

Confusion-graph coloring with supplied side information is an established conventional result; compare [Bar-Yossef et al., Index Coding with Side Information](https://research.ibm.com/publications/index-coding-with-side-information) and [Alon et al., Broadcasting with Side Information](https://arxiv.org/abs/0806.3246). Here reads are separately paid, so one color class may need its own admissible decoder after a request. The independent verifier proves each lower bound by a maximum feasible cell size and literal projection, and checks feasible partitions, minimal linear and uncoded comparators, and true branches. No new coding theorem is claimed. The result isolates a cost shift: internal standby storage can fall when the environment preserves authentic distinctions and an affordable path to read them.
