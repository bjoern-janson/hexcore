# 2166 · Unequal futures make early prefix capacity a packing problem

For each genuine early state x, every allowed continuation must share the same early prefix. So the distinct future histories explained by x are an indivisible block of size w_x when choosing an early prefix; each prefix has at most 2^c late words. An exact causal encoder is precisely an ordinary packing of those blocks into 2^b prefix bins of capacity 2^c. Conversely, in each bin place each allowed late state in a disjoint suffix interval. Knowing the support weights at installation does not predict which early state or late continuation occurs.

Across 7,296 scopes, the exact code worked in 1,687. The all-at-once bound with a maximum-item check still falsely approved 34. Even optimally reordering states while insisting on equal early group counts rejects 13 valid codes. Ordinary first-fit decreasing fails one valid scope. Independent verification enumerated actual unlabeled set partitions and checked 21,629 literal reachable histories of the constructive codes.

Minimal examples with two prefixes and four late words each: weights (3,3,2) cannot fit despite summing to eight and fitting individually; weights (4,2,1,1) fit by placing 4 alone but cannot fit in equal-size groups. At capacity eight, weights (4,3,3,2,2,2) defeat first-fit decreasing but pack as (4,2,2) and (3,3,2). All tasks decode the actual joint pair, so no recovery is secretly relaxed.

This is ordinary bin packing arising from causal release and fixed observed prefixes, not a new packing algorithm. Unknown changes in which continuations are possible, actual route time, and work to find a packing are separate. Replay with `sh replay.sh`.
