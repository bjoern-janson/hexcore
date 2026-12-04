# A real ride restores a blocked last hop, not the whole route

On the occupied last-edge geometry, one unit with immediate
return covers 26/544 without the physical clip and 118 with it,
matching the unaffected conventional route. With delayed return
it recovers 50 additional cases. The unit must really be at the
near junction when the load crosses; the actual one-hop ride
does not conjure a unit from the depot.

The optional blocked-socket fault collapses the one-unit score
back to the no-clip result. Two units recover a few cases by
prepositioning earlier or using the real detour. The main gain
is removal of the shared edge's extra contention by coupling
to an actual load, not a superiority to an uncongested route.
Run `bash run.sh` inside the bundle.
