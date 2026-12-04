# A witness family for a near-half-ring sensing lower bound

Let n=4k or 4k+2, k>=2, with n/2 occupied sites and one
available exchange 0→1. The two current required contact sites
are 1 and q=n-(k-1), known in both worlds. Set r=2k-3. The
radius-r view of the edge sees indices 0 through r+1 and
n-r through n-1. In both worlds occupy 0 and 2 through r+1
in the visible part and leave the other visible sites empty.
The remaining occupied sites are the first m or last m
consecutive positions of the hidden interval [r+2,n-r-1],
where m=2 for 4k and m=3 for 4k+2. Call these WORSE and BETTER.

Before the exchange, every load needs at least one move to
fill site 1 and at least k-1 to fill q. Donor 0 can make
the k-1 backward hops to q through empty sites, and the
separate donor at 2 fills 1. Both optima are exactly k.

After the exchange in BETTER, the rightmost hidden donor
can reach q in k-1 forward hops through empty sites, and
site 1 is already occupied. No donor starts closer to q,
so the new optimum is k-1.

After the exchange in WORSE, donor 1 is at distance k from
q, and all other donors are at distance at least k+1.
If donor 1 is sent to q, a separate donor needs at least one
hop to 1. Otherwise filling q alone takes at least k+1.
These are rigorous transportation lower bounds because
each physical unit has a conserved trajectory to its final
location. The adjacent reverse 1→0 plus the original
construction achieves k+1.

Thus the same observed edge, stock and fully known current
pressure force opposite choices **at any size in this
family**. Radius at least 2k-2 is necessary to agree with the
exact shortest-current rule on every allowed state. This is
not a lower bound against all approximate or task-specific
policies. If some previous authentic observations recover
the hidden material, the input information is different.
