# 1054: Can a sparse physical ring preserve FIFO when an urgent item reuses the captured head?

At an actual capture, try placing the same-boundary urgent
item in the true just-freed head cell. Later consumer order
is anchored at its next genuine FIFO head and reads occupied
sites clockwise. No added per-record pointer or timestamp
may carry the order. Compare actual strict contiguous tail,
an explicit paid logical tail-link splice, sparse clockwise
order with honest unused holes, and a matched attempted
reuse of internal holes called out when it reorders work.
Track physical storage unable to accept normal work, genuine
head/tail traversal needed, and all old stock. Capture
guarantee must not ride on silently dropping queued work.
