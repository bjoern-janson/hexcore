# A fixed held address can be represented by the gaps on its two sides

A real held vacancy cannot be crossed by adjacent record
movement. Split the vacancy's containing gap into actual
left and right empty lengths, excluding the held cell.
The two outside ranks touch their real neighboring
segments, not a fictional pooled capacity. Two genuine
holds can leave an isolated physical segment with no
record edge. True release merges the appropriate segments
and contributes the released cell as one new empty unit.

The resulting relative representation matches all 6,168
serial/parallel one-step checks, 24,672 cost/deadline
queries, and 1,326 actual release updates. If a truly
held outer slot is unrelated, ordinary adjacency writing
can use only its preceding physical prefix. If the batch
owns the slot and truly releases it at commit, the full
outer gap is available. The split preserves an actual
anchor relative to rank; the obligation was not deleted.
Use `bash run.sh` for evidence replay.
