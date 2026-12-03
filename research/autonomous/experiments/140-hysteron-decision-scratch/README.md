# A one-bit question can cost almost a whole backup

Asked only for the highest stored bit, a controller in the declared positive closed-pulse hysteron bank must still back up almost the entire word if it also has to restore it. This is not a hard Boolean inference problem: the necessary probe reaches the high threshold and erases the other retained values along the way.

More generally, let D count lower assignments x for which f(x,0) differs from f(x,1). The 2D original words in those pairs must all eventually cross the highest activation threshold, since all earlier allowed behavior is identical under the paired values of the hidden bit. At the end of each world's first such pulse, only one physical high bit remains, selected by the command. Entire state (observer plus remaining material) must still distinguish all 2D originals to restore them. It follows that the observer has at least D states there, or ceil(log2 D) bits of state capacity when D is positive. Its program index, past asked questions, retained actuator command, alternative storage, and externally visible time all count if later used. The result is a scoped lower bound at that point, not a general claim of total controller sufficiency or optimal pulse cost.

- Highest bit and parity both have D=2^(m-1), so both require near-full backup capacity at the cut. In contrast the lowest bit is a one-pulse read with conditional low-only reset and leaves all other bits untouched; no highest-cut bound applies.
- AND and OR have D=1. A fixed ascending scan can stop at an absorbing bit and restore the known uniform lower prefix without remembering the whole word; the index/stage and transient counter still cost storage. For m=8 they reach the highest threshold on only two of 256 initial words; average ~3.98 and ~2.00 pulses, respectively, compared with ~12.50 for the tested full-bank repair method used on highest-only and parity. Parity also uses one accumulator beyond the payload scratch in that constructive comparison; the lower bound is not claimed to be attained for arbitrary predicates.
- For a threshold predicate sum>=k, the exact D is choose(m-1,k-1). This ranges from 1 at the extremes to near the full-bank scale at the center. For m=8, D=35 implies at least six bits of state capacity at either central threshold. Logical output length alone does not determine the repair burden.

All 508 initial words across m=2..8 and all five implemented predicates were tested against physical-event and separate abstract transition formulas; every decision and restored word is checked. Existing dedicated nondestructive address/read hardware changes the problem. No claim concerns arbitrary waveforms, a new decoder that observes analog state without flips, or a hardware demonstration. The result is a continuation of study 139's repair trade, scoped to a supplied memory geometry.

Run bash run.sh. Python 3 standard library.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `d51966143adb034d8278c3f6537bbe29ba6a2a9663d4d80cbbe851ade3ee9846`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
