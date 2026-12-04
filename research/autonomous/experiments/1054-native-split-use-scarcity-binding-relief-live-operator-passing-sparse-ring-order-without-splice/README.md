# Sparse cyclic order removes the tail-link write by leaving some slots unusable

After a genuine dequeue, append the urgent item at the
actual freed head. Reading occupied cells clockwise from
the newly advanced oldest item preserves all older FIFO
order: the freed site is encountered last. A separate tail
splice is not necessary for that same-place transfer.
Ordinary new admissions must not fill an internal hole
as if it were the newest site; a real overlap then puts
newer work ahead of older work. Leave those holes stranded
or pay another real move or link.

At eight sites, five originals, one spare permit and two
return ticks, both compared policies use 16 consumer
rounds. Pricing actual sparse scanning gives 111
interactions versus 29 for the matched conventional
linked arm with installed link access. Up to six holes
are stranded on the recorded sparse interaction witness.
The order bookkeeping moved into physical layout and
observation, not a free performance improvement over
links. `bash run.sh` verifies and replays the traces.
