# 2153 · Stored future options shrink if the surviving source cannot be read reliably

The joint record from [2150](../2150-native-sun-valued-joint-recovery-code/) assumes the surviving original factor is readable. We replaced that assumption with a genuine coordinate erasure (location known) or a genuine unknown substitution, while still requiring exact missing-source recovery and exact product when both sides vanish. Every pair of true worlds whose surviving-side observations can now coincide and demand different recovery must get a different recorded symbol. This is ordinary zero-error graph coloring, not persuasion to treat a damaged side as intact.

| Field / length | Exact side | One known erasure | At most one unknown substitution |
|---|---:|---:|---:|
| F2 / 1 | 3 | 4 | 4 |
| F2 / 2 | 8 | 14 | 16 |
| F2 / 3 | 20 | 39 | 60 |
| F3 / 1 | 5 | 9 | 9 |
| F3 / 2 | 21 | 47 | 81 |

Counts are exact required symbols from coloring real per-product ambiguity graphs with disjoint result bands. In the binary length-three example, a single known erasure is enough to take the ideal five-bit joint record back to six fixed bits, the same storage size as keeping both exact originals (which trades later arithmetic for robustness). One unknown flip increases the alphabet again, though not the rounded bit count. For length one and two, one unknown substitution can make **any** two possible readings collide on either side, wiping out the entire storage saving relative to complete sources.

Independently checked 2,634 literal permitted damaged readouts against the true recovery/observed-value assignments. This models uncertainty in the actual future reading, not damage to the persistent record, channel probabilities, or decoder energy. No actual Sun output family or global result follows. Reproduce with `sh replay.sh`.
