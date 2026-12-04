# Conserved spooled length can perform the turn count

A real material stroke reverses when it cannot supply
the next arc, then reclaims exactly the same line on
reverse traversal. No extra digital traversal count is
required. It still needs enough real stroke to cover
all but one actual arc. Under actual delay jitter, eight
uniform arcs of unit length succeed with seven units,
45 ticks rather than the edge-count comparator's 43
because the real stops cost time. One real unit of slip
defeats the exact-length arm. A real spare unit restores
the guarantee, now 49 ticks. Alternating true arc lengths
of two and one require eleven units rather than seven.

Neither line conservation nor having an end-stop grants
a sufficient physical sweep. The count was moved into
installed spooled material and geometry; the stock loss
negative proves that equivalence has operational limits.
No claim of free propulsion or independently inferred
range is made. Run `bash run.sh` for the actual traces.
