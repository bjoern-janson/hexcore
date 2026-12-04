# The full demand family identifies the access topology up to permutation

For any role subset T, take the largest feasible request
multiset supported entirely in T. Its size F(T) is exactly the
number of real units whose access sets intersect T: each of
those units can serve one compatible role and no other unit
can help. Thus N minus F(complement S) counts the units whose
entire access set is contained in S. Subtract the counts for
proper subsets recursively to recover the number of copies of
each exact access type. The scope multiset is determined, though
the identities and locations of identical units are not.

Therefore preserving every affordable unpriced demand multiset
cannot turn crossing scopes into nested ones in this stationary
one-use model. This is an application of the established
coverage-function inversion, not new general mathematics. [Chakrabarty
and Huang, Recognizing Coverage Functions](https://arxiv.org/abs/1205.1587).

All 329 inventories recovered. Across 216 distinct one-edge
relocations that preserved aggregate counts at each role, none
preserved the complete future family. As many as 192 looked
identical under a two-request horizon. There were 2,052 distinct
crossing-vs-laminar aliases in the two-request bounded comparison.
So a shorter horizon can genuinely permit simplification, but
cannot certify it against unrestricted requests.

No price, delayed access, interactions or adaptive supply changes
are bundled into this proof. Run `bash run.sh` inside the archive.
