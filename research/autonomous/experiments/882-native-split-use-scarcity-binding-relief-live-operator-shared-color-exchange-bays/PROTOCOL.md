# 882: Can one real exchange bay replace pervasive bilateral gates?

Two nonfungible stock classes on a true line, with h genuine vacancies and
otherwise ordinary adjacent transport. Remove ubiquitous occupied-slot swap.
Provide actual bilateral occupied swap only on selected edges. Test whether
this sparse machinery restores all, some, or none of the lost composition.
Do not count relabeling, teleportation, or external parking as an act.

Hypothesis: with n positions, m=n-h atoms and bay edge (i,i+1), the adjacent
ranks k,k+1 of the hole-deleted word can meet there exactly for
max(0,i-h) <= k <= min(i,m-2). Reachability is equality of the color counts
in every rank interval induced by the union of such adjacent-rank links.
Even unlimited time then cannot move a class atom across any missing link.
Universal composition requires all m-1 links; minimum static bay count is
ceil((m-1)/(h+1)). Test both claimed equivalences and the exact minimum.

Enumerate every bay subset and balanced two-color occupancy for n=4..7,
h=1..min(3,n-2); compute genuine physical components from one seed at a
time and compare to canonical abstract rank-block signature on every state.
Compare no bay, one center bay, minimum constructive bay cover, and all
bays. For n=4..8 at h=1,2,3 compare exact unit-cost distances and fractions
under 2n actions on the all-bay versus minimum-cover arms; record the
worst exact slowdown with executable paths; report separately how many
occupied exchanges a distance-optimal path needs in either arm. True
occupied exchange is a distinct primitive, counted as one event rather
than claiming its physical work equals a vacancy transfer. Use
lexicographically least bay combination among all minimum covers and
deterministic BFS edge order. Add one witnessed impossible state, and
test how relocating the same bay changes preserved rank boundaries.
Defeat: any mismatch in components or minima, or a tight-budget foil to
substituting sparse bays for pervasive gates. A positive reach result
with slowdown is relocation, not removal of all constructive work.
