# Opposite-end pressure needs no arbiter when the real paths are disjoint

For requests at extreme opposite ports, their first free
actual sites are the lowest and highest vacant positions
of the ordered arc. If at least two vacancies exist and
both allowed paths are individually feasible, they use
disjoint tokens and different destinations. They can
execute together and either serial order produces the
same real physical result. All 9,044 feasible such
extreme cases satisfy this, including independent
hard/asymmetric token permissions. The 44 both-
individually-feasible extreme conflicts have only one
actual vacancy.

At nested ports, global spare count is weaker. 141 cases
have both requests feasible separately but overlapping
pressure paths with no successful order. No local
arbitration can create the jointly missing reachable
vacancy. The proof uses real ordered access, not
global knowledge of future relevance. Run `bash run.sh`.
