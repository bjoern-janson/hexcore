# 883 · Real vacancy detours remove the occupied-swap primitive

Two nonfungible classes can pass without an occupied-to-occupied swap
if the line has genuine local passing links. A three-slot window with
an ordinary edge between its outside positions admits a three-slide
exchange of its two atoms through the real vacancy. No atom overlaps
another, no extra material is created, and every crossing consumes a
plant event. The geometry is doing real work.

**Exact.** For n slots, h holes and m=n-h atoms, a distance-two link
from i to i+2 can reverse adjacent occupied ranks k and k+1 precisely
when `max(0,i-h+1) <= k <= min(i,m-2)`. For an actual word change the
middle slot is occupied, one end is occupied, and the other end is a
real hole. Counting slots left and right gives the bounds; vacancy-only
line transport can put any eligible pair in this window. A triangular
slide sequence realizes that particular adjacent-rank exchange and
returns the hole. With any fixed subset of such links, the same
rank-block proof as in 882 gives exact reach. A detour covers at most
h links, and groups of h adjacent rank links can each be covered, so
the least universal number is `ceil((m-1)/h)`. There is one fewer
covered rank adjacency per local window than with direct bilateral
interchange because the third slot must absorb an actual vacancy.

The 176 fixed topology/inventory component checks all agreed; 14
distance fixtures comprised 831,188 ordered pairs. At the same stock,
vacancy count and deadline of 2n actual events, pure line reached
65,700 pairs, one centered detour reached 221,820, selected
minimum universal-size detours reached 664,590, dense detours reached
830,144, and selected minimum bilateral bays reached 428,984. Detours
can also shorten ordinary travel; that is why some cases improve
substantially and some slow down. The tested sparse detour layout
could cost 12 more or 27 fewer events than the sparse bilateral arm.
The one-color input check already has full reach using ordinary line
transport; the new physical affordance is specifically bypass of
order constraints.

**Bound.** This is elimination of the *occupied swap*, not of
passing, observation, routing, or topology. Some sparse detour arms
use more furnished links than there are gates in the sparse bilateral
arm. Edge counts and actual plant events are separate and do not
measure energy or implementation area. The optimum here is the
number of distance-two detours for unbounded reach, not their timing
or an optimum over arbitrary graphs. This does not yet show spontaneous
formation of a passing contact.

Replay via `bash run.sh`. Output includes exact event distributions
and constructive shortest witnesses with actual token-to-hole moves.
