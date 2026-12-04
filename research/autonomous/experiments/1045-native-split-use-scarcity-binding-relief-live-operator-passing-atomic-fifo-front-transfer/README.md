# An atomic dequeue creates a real no-passing frontier in a FIFO

With six mutable records, a real check-and-dequeue
captures the defect in at most six operations even if it
moves arbitrarily among remaining eligible records. A
protected split check takes 12 (18 when protection is
separately paid); ordinary actual reread at commit also
takes 12. A stale nonbinding check and a live snapshot
followed by capture of its old address both fail under
one real move. An ordinary physically frozen snapshot
and FIFO scan succeeds in seven; it purchases actual
immutability rather than reading a moving writer twice.

A real writer that can reopen previously processed
records destroys the monotone frontier. One reentry
costs two extra operations; unrestricted reentry leaves
an exact nonterminating trace. One truly fresh append
is counted rather than reused or treated as complete.
An epoch rule can legitimately exclude later admissions,
but that is not current recovery. This transfers the
boundary principle without geometric excluded volume.
Use `bash run.sh` for evidence replay and the preserved
initial append-model correction.
