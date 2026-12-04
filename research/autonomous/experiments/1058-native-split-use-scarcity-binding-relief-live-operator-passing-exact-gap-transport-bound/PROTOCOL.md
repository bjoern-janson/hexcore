# 1058: Is sparse FIFO compaction exactly ordinary transport of empty capacity?

Use the known exclusion-to-gap coordinate change, with
ranked FIFO records as boundaries. Count empty sites
between each consecutive pair, including the legal outer
gap. Crossing a physical record consumes one real move
and transfers one unit of empty capacity between adjacent
gap coordinates. Compare the predicted sum of cheapest
hole-to-outer distances to an independent physical
rearrangement oracle, with equal and rank-weighted motions
and actual pinned records. Then hold one fixed absolute
physical vacancy and test whether a gap vector no longer
suffices to classify exact reachable admission room.
