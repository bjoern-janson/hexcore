# Study 3196 — An unknown veto can force almost every fixed polarity to be installed

In this exact actuator family, n read-only binary controls index N = 2^n branches. A cheap one-control action swaps the two data lines in a whole halfspace; a real singleton seat acts at exactly one branch. Earlier live duties veto any action that touches a protected branch. These yields are exact logical resource counts; they do not model n-input circuit area, energy, or configuration time.

| Old scope information before choosing fixed seats | Minimum singleton seats |
|---|---:|
| No protected branch | N − n − 1 |
| A specified nonempty set S | N − size(S) − number of coordinates constant on S |
| At most one unknown protected branch | N − 2 |
| At most two unknown protected branches | N |

**Derivation.** Without a veto, halfspaces generate the affine functions of n bits, rank n+1. If S is nonempty, the only surviving halfspaces test the opposite value of a coordinate that is constant across S. Starting from a known branch in S and flipping one such coordinate provides a separate witness for each legal halfspace, so their rank is exactly the number of constant coordinates. Independently installed singleton rows can complete any resulting basis, one per missing dimension.

For an unknown single protected branch s, quotient out the mounted singleton coordinates. At each remaining unmounted branch b other than s, the available original halfspace column is the vector b XOR s. If at most two branches are omitted, these columns are always independent (two distinct nonzero binary vectors). Conversely, any three omitted labels a,b,c admit a fourth label s = a XOR b XOR c. Those three still lie outside the veto, but their residual columns sum to zero. This defeats the bank no matter how many total operations it runs. Two vetoes are stronger: an antipodal pair forbids every single-control halfspace. For any missing branch, choose an antipodal pair excluding it; that branch cannot be acted on. The scope itself may already be known by dispatch, but the fixed mounts had to be chosen earlier.

Exact exhaustive inventories through four controls, literal closure through three and over 47,000 constructive triple witnesses validate the bounded codes. Known-scope rank and constructive extensions were separately checked. One physically rekeyable singleton can sequentially cover an arbitrary allowed support if it can be rekeyed without writing data and time is unlimited; a continuously held old seat is not that spare. This is a linear-algebraic explanation, not a novelty claim for rank or affine dependence. Pair or more general gated primitives change this resource model and are not ruled out.
