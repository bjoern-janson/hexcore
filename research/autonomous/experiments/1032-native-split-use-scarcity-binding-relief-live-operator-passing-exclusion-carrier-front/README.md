# Non-passing volume replaces a gate, but only real contact guarantees progress

On a line, a role token and the parcel carrier cannot pass
because both occupy real volume. The carrier itself preserves
the order, without remembering any past visit or driving a
separate gate. With n outlets, actual advance-linked
acceptance guarantees n+1 ticks including pickup. A blocked
advance that physically holds both endpoints for a separate
paid transfer guarantees n+2. Both match their quiet-stock
clocks at sizes 3–10 under up to two possible local hops.

Separate offer and advance can livelock: the role moves away
just before each offer, then occupies the next cell again
before advance. The order never reverses. Triggering a
separate offer on blockage without actually retaining contact
also fails. A transparent carrier or one real physical bypass
allows an actual role to slip behind, defeating the otherwise
successful fused contact. The geometric invariant is not
liveness. This bounded case eliminates a separate lock register,
not excluded volume, paid acceptance, or the boundary topology.
Run `bash run.sh` for raw replay and the preserved trace repair.
