# 1938 · A richer pore grammar reveals a difference, but still depends on contact order

The old uniform one-exchange screen is exactly calibrated. Three small alternatives are tested separately against its full old reachability: one extra stock body, a second disjoint exchange available uniformly, or distinct single exchange laws physically installed at the two sites. Only actual reachable legal members are compared, and output is the real occupied/empty contact.

- **One extra stock body:** no split. At a single outlet the three available internal sites leave only one legal placement per rule, and at two outlets no three-body placement clears all required mouths.
- **Two uniform exchanges:** 28 different within-orbit legal pairs at each single outlet across the full six-order observation vector; 16 of those also split in the prescribed clocked order. No dual-mouth split after imposing both actual clearance conditions.
- **Distinct installed exchanges:** four splitting pairs at each tested interface including the dual one. This costs a spatially nonuniform rule, unlike the uniform two-exchange variant.
- **Strong defeat:** none of the 1,023 tested rule configurations contains a reachable change to a nonaffine response shared by all six schedules. No pair has two different stable responses across all six schedules, and there is no robust nonaffine direct-rearm witness. The same-resource fixed placements span every prepared state by construction.

A concrete uniform example uses local occupancy exchanges 1↔2 and 3↔9. One right contact moves the old singleton from site 1 to 2. At the lower physical outlet the nonaffine output map 0010 moves from schedule RLRL to LRLR; other orders can give the all-zero map. This is an actual change of operation **under a declared clocked interface**, not a self-organized schedule or release law.

The independent checker used token-ID transitions and actual return before reversal for 431,568 admission trajectories. It reproduces all orbit signatures, witness paths and configuration hashes. Run `sh replay.sh` (Python standard library, POSIX shell and sha256sum). All conclusions are finite; no novelty relative to general conservative automata is claimed.
