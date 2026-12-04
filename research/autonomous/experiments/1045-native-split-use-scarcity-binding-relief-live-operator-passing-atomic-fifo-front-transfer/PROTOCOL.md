# 1045: Does the no-passing principle transfer to mutable FIFO processing without physical volume?

A real FIFO holds n externally writable records, exactly one
live defect, and an actual consumer that reads and can take
ownership of the head. Compare an ordinary immutable snapshot,
atomic check-and-dequeue, separated read and acknowledgment,
and a genuine ownership guard protecting the in-flight head.
Between paid operations a defect may actually move to another
eligible record, provided mutation uses its admitted writer
scope. Test only unaccepted records, a queued reentry write
behind the frontier, and a distinct new appended record. Test
whether actual completion applies to the promised initial
epoch or the wholly current queue. A detected defect must be
physically captured into consumer custody to count; a stale
reading is not a capture.
