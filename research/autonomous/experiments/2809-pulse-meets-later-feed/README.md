# Study 2809: A moving pulse and a later feed can compose

A real single trigger advances one occupied edge per tick. It can only use edges present at the beginning of that step. We compare exact-length walks frozen at emission to actual time-expanded walks, then independently relax whether a live source feed must be available at trigger emission or only at its actual receipt.

Across 37,116 scopes, a full exact static walk improves on the older shortest-only report (11,356 versus 10,439). Neither allowing evolving paths alone nor allowing later feed alone improves those 11,356. Both changes together recover 410, to 11,766. This is a genuine compositional effect: a useful structure becomes connected while the other effect is in transit. A true one-tick wait raises the bound to 14,053 but needs actual physically funded storage. The simple local non-backtracking comparator loses 1,715 previously possible cases while recovering 76 under the later-feed variant.

Exact independent literal replay confirms the causal ordering and no duplicate triggers. Ordinary time-expanded routing explains the whole effect. It does not show that an arbitrary physical medium supplies path selection, wait capacity or reliable arrival at no cost.
