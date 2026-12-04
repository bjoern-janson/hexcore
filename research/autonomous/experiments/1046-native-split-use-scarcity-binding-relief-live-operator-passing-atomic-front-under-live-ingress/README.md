# Bounded FIFO capacity does not imply progress under real mutable ingress

Actual check-and-dequeue keeps removing the head, but a
real writer can refill the finite queue and move the defect
to its tail indefinitely. With six initial records and one
spare slot, one admitted append per consumer round gives
a repeatable losing loop under either phase order. With
real spacing two, matched worst clocks are 12 when appending
before check and 11 when appending after; two extra burst
admissions increase those to 14 and 13. No ingress gives six.
The finite queue capacity limits stock, not the count of
genuine identities admitted over time.

On any noncapturing prefix the queue retains a defect and
its physical count after t successful consumer moves is
initial count plus real writes minus t. A true eventual
strict excess of service forces capture if otherwise it
would leave no live record. Excluding new records from the
defect scope protects the original capture promise but
explicitly removes a class of future writes. No predictor
or cheaper estimate was involved. Run `bash run.sh` for
3,240 exact paired phases, clocks and recurrence witnesses.
