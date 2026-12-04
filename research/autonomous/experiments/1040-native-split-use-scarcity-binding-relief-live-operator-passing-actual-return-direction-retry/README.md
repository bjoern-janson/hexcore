# Let the last true failed loop choose the next direction

One actual parcel carrier, no separate parked stock or
long physical hold, and no orientation reading: continue
until genuine delivery or actual return to the hub with
the parcel still present. At that return, reverse direction.
When the role can stay or take an actual nearest-neighbor
hop in its currently allowed direction, with at most r real
direction reversals, the exact worst clock is (r+2)n,
including pickup. An eight-site ring needs 16, 24 or 32
with zero, one or two reversals, rather than a remembered
destination or a role predictor.

For every failed full lap there must be some moment at
which the role direction matches the carrier direction.
Otherwise real counterflow with no passing guarantees
contact in at most n−1 steps. Matching moments on consecutive
failed laps require distinct role switches. At most r+1
failed laps are possible and the last finishes in n−1
steps. For the lower bound the role can follow the same
direction through r+1 full laps, changing direction as each
required lap begins, and keep a fixed physical offset.
Choose that initial offset so that on the final opposing
lap the stationary role is as far away as possible.
Real travel, initial pickup, genuine return and opposite
contact are all charged.

A prior truthful orientation read is faster when its
referent persists, but one actual switch can make it
inadequate. Repeat true read on actual return is a faster,
stronger paired control. Arbitrary continued reversals
or a real passing bay defeat return-only assurance.
The simpler medium works because environmental direction
actually persists and the topology preserves physical
order, not because direction ceases to matter. Run
`bash run.sh` for all 192 exact cases.
