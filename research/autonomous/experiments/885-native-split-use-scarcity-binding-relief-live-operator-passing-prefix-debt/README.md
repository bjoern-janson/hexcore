# 885 · The passing contact is local; useful direction may not be

Take two unlike adjacent atoms in the actual vacancy-carried passing
fixture from 884. The same local stock and goal contact can require
opposite decisions about whether to pass now. In an eight-atom case,
the current and requested six-atom neighborhood both read
`AAABBB` in each world. The hidden terminal colors differ, making
the signed debt at the central seam +1 in one world and -1 in the
other. The observed pair is AB in both cases; its possible swap
reduces necessary work in the first and increases it in the second.
The model's fixed read radius is genuinely insufficient for an
always work-decreasing decision. Proof is not an impossibility of
eventual correction via exploration or a better observation channel.

**Exact.** Write D[k] for the current number of A through rank k
minus the goal number there. A real occupied order-crossing of
adjacent unlike atoms changes only D[k], by one. So at least
sum|D| such acts are necessary. If a positive excursion of D begins
at rank l and returns to zero at r, the current symbols at l and r
are respectively A and B. There is an AB transition somewhere
between l and r while D[k]>0. Exchanging there reduces sum|D| by one.
A negative excursion gives the reverse. The standard path transport
bound is therefore exact and is not a new general sorting theorem.

| Finite controller with real hole travel | Exact outputs of 22,546 | Within 4m events |
|---|---:|---:|
| Restarted signed-prefix scan | 22,546 | 3,168 |
| One-site mismatch descent | 6,193 | 3,167 |
| Two-site mismatch descent | 3,490 | 2,714 |
| Fixed sweep with generous offline early stop | 2,102 | 271 |

The scan always attained the conventional exact passing-count
minimum, but separately spent 943,658 actual ordinary repositioning
slides, plus 234,648 turning slides around 117,324 actual passing
moves. This does **not** make its full plant latency optimal.
It queried 543,002 goal contacts and 1,086,004 stock contacts.
It starts the counter afresh each physical sweep, consults a true
goal tape aligned to atom ranks, and stops after a no-exchange
sweep. It has no memory of which possible future goal will matter,
but current task structure is not free. The first run charged an
extra goal read to the scan; both versions are preserved with an
isolated accounting correction and unchanged physical outcomes.

**Bound.** Geometry eliminated the swap primitive, not the
information needed to select useful passes. The next question is
whether actual local interactions can embody that signed debt without
a numeric counter or a relocated memory that costs just as much.
Replay with `bash run.sh`.
