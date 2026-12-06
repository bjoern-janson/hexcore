# 2518 · Route the next arrivals without consuming the newly empty bay

Old productive draining leaves at least one real empty bay. If the next old-service arrival can use either address, putting it in the already occupied bay can preserve the option without a separate reserve latch. A conventional occupied-first policy makes exactly that choice under the same observations. Across 32,400 exact fixtures it guaranteed timely joint delivery and an empty bay in 2,415 cases, vs 1,980 for blind A-first (counts are not paired subsumptions). A stronger ordinary contingent scheduler reached 3,000, vs 3,148 with the second address known up front. Old service alone was robust in 17,736. Reserving a fixed bay with a paid one-tick interlock never beats exact scheduling, which already has the ability to reserve it. The model tests no separate persistent reservation state, not zero control circuitry or zero reads.

Limits:
- Flexible deliveries can be required to use the occupied bay to preserve empty space. With spare capacity at B but both deliveries due at ticks 1 and 2, a B trip taking three ticks defeats every policy; routing to A still serves both old deliveries.
- Starting from two empty capacity-two bays, the first either-address delivery is due at tick 1. The second arrives at tick 1 and is pinned to A or B, unknown before then. Old duty is feasible and either known-address instance can keep a bay empty, but no timely policy can preserve that benefit against both addresses. Each wrong early placement is irreversible in the model. Knowing which bay is empty is not knowing which position will be needed next.

Thus shared ingress can preserve the option created by earlier work only under real route compatibility, headroom and slack. Savings are fully explained by conventional admission and serial scheduling here. Arrival constraints are not labels that a policy may choose to ignore.

Run `sh replay.sh` (Python standard library, sha256sum). Independent nonrecursive schedule enumeration checked 226,800 verdicts.
