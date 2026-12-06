# 2144 · Two actual binary shift chains can share a product

The first open 2143 binary gap closes at **11**, not the independent-chain sum 12: (I,J^2) on eight coordinates has two real chains of size four. More generally, for a power (J^s) of one (n)-coordinate binary shift in this specified two-slice pairing, the exact rank is
[
n+\max(\min(s,n-s),\lceil(n-s)/2\rceil).
]
The lower combines the true invariant-polynomial obstruction of [Sumi–Miyazaki–Sakata](https://arxiv.org/pdf/0808.1167#page=7) and the projective rank sum. The upper explicitly shares the two-output linear forms across physical coordinate chains, not merely across labels.

For two even chains of length at least four, start with the actual subspace (U=\langle e_1,f_1,e_4,f_4,e_3+f_2\rangle) on the first four coordinates of each, using the orientation where the shift maps (e_i\) to (e_{i-1}\). Add one alternating later basis coordinate per remaining pair in each chain. This (U) contains the two actual null directions and is disjoint from (JU); (JU) and ((I+J)U) are complementary. Project onto the former along the latter, call it C. Then (J+C) annihilates (U). Writing the pair as ((I+C)+C) and ((J+C)+C) realizes one fewer true product per pair of even chains than the independent arithmetic.

All chains of a power of one shift have lengths differing by at most one. If even chains have length at least four, pair these when possible and use the exact single-chain bound on the others, meeting the projective lower count. If the even chains have length two then the other lengths are at most three, and ordinary independent constructions already meet the invariant lower count. This is not a general tensor direct-sum theorem or a statement about other finite fields.

Exact ground factorizations verified all 496 profiles through 32 coordinates; 77 demonstrate true sharing relative to independent accounting. Independent dense replay checked 1,056 evaluations, plus exact basis impulse factorization. The dimension test correction is recorded in [RUN-NOTE.md](RUN-NOTE.md). [Smallest archival gap](../2143-native-sun-lacunary-decoder-chains/). No actual Sun output family or global identity is assumed, and no strong external claim follows. Reproduce with `sh replay.sh`.
