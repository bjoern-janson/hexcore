# 153 · Recovering safe spacing without a parallel clock

A homogeneous serial traffic rule can erase a spacing error without inferring which error occurred: allow each carrier one forward site only if it can see at least (m+1) consecutive vacancies. Vacancies above (m) circulate backward until a deficient gap absorbs them. The conserved quantities are carrier count, cyclic order, and total vacancy count. No payload reads or corrective steering are performed.

## Exact finite replay

With positive spare vacancies, the guarded serial rule recovers from every one of the 1,366 enumerated initial configurations and does not leave the protected set at any individual move. Across the frozen cases the worst recovery is five rounds for (m=1) and eight for (m=2). Once recovered, every fair serial round makes at least one actual hop. At exact density, all 246 tested initial states also recover, but the result is immobile. With too few vacancies, a protected state is physically impossible.

Standard point exclusion in parallel recovers the one-empty-site condition in all same-size cases; it cannot generally recover the two-empty-site condition. Under arbitrary serial ordering it is not even safe from a previously protected state: on a four-site ring, front gaps ((1,1)) briefly become ((0,2)) after the first hop. A repeated reversed order keeps ((0,2)) as the exact round-end state on that ring. For a stronger matched comparator, rigid exclusion of extended carriers is exactly equivalent to the local guard **after** protection: subtract (m) from every gap to get ordinary point exclusion. It cannot represent overlapping extended carriers without an admission/repair rule.

## Why the parallel clock is not necessary here

Let (D=sum_i(m-g_i)_+) be total deficit and (E=sum_i(g_i-m)_+) total surplus. A guarded hop never creates a deficit and can only move one surplus vacancy one link backward or use it to reduce (D) by one. While (D>0) stays unchanged, sum the backward distances of all surplus units to the first deficient gap in that direction. Every hop lowers this nonnegative potential by one, until a deficit is filled. If total vacancies are at least (km), (Ege D), so any deficient state has an enabled carrier; the first hop cannot be lost to a full round with no hops. Thus every sequence of rounds with all carriers visited achieves (D=0). There, strict positive slack ensures a first hop in every round; zero slack means no hop is permitted. This argument covers finite rings in the declared movement model independently of the enumerated sizes; the measured round bounds do not generalize automatically.

**Cost transfer:** phase coordination and state identification are unnecessary for this one task, under atomic local updates and bounded opportunities. The replacement is additional spatial reach, vacancies for continued motion, and waiting through local transfers. Absolute clock-free elapsed latency, exact labelling/orientation, and general-purpose adaptive computation are not demonstrated. Run `bash run.sh`; the JSON includes first-entry ranks, exits, avoid cycles, and worst traces.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `f443ea809589a3081941243cb9acb5b945b92dac59a1011f22c5b646d809b24e`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
