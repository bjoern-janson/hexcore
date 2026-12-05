# 1605: What one bit saves depends on the late-request menu, not a forecast

Same outlet-only adjacent swaps as Study 1604. All placements of the named parcels remain possible and the identity that will actually be requested stays unknown. Only the menu of possible future requests is known when encoding. The width-six line has blind worst work 21 moves. One bit reduces that to 11 moves if the request has one possible name, to 16 if it has exactly two, and not at all for three or more. Adding one tick to read makes those totals 12, 17, and 22; the last is dominated by paying no read at all. Best tested ordinary two-name heuristics in width six cost 20 moves plus one tick. Exact results at widths three, four and five agree. The simple constructive rule below uses two position comparisons, not a fitted predictor.

## Two genuinely unknown alternatives

Call the possible targets A and B. Use one bucket that excludes A at farthest slot p and B at second-farthest q. Use the other that excludes A at q and B at p. They cover every order: to violate both buckets the same name must occupy two slots or two names must occupy the same slot. A useful archive bit is therefore just whether A is at p or B is at q. Worst-case movement drops by n-1 (from the distance sum) because each bucket omits at least one of the two farthest slots for each role.

That is optimal. To improve at all, each bucket needs a nonempty omitted set for each possible name. Any omission for A in the first bucket and B in the second must be the same slot, or a valid order could violate both. Thus both of those sets are a common singleton. The other cross pair must be another common singleton. They must be distinct, since a shared same-name omission would leave an uncovered order. The best two distinct omissions have minimum distance n-1.

For three or more names, any omitted positions in different buckets for distinct names must likewise coincide. With a third name, that forces all chosen omissions to the same position; then the order putting a requested name there is uncovered. Thus the bit cannot help the worst branch even when only three names matter and there are arbitrarily many filler parcels. The cost of the earlier storage is real; knowing the menu is a structural assumption, not foresight about the realized request.

## Three buckets

For the full set of possible names, three buckets can improve the blind **movement** guarantee at widths three and four; no three-bucket code can do so at widths five and six. This result is an exact finite cover check, not an extrapolation for greater widths or a paid-clock comparison. The first solver enumerates complementary whole-placement support, with symmetry reduction on the first forbidden-position profile; the independent C++ verifier instead infers remaining possible placements from pairs of mutually compatible excluded cells. Both return the same four feasibility results. The C++ check is developer verifier code, not a dependency of the independent scientific runner.

The retained bit does not bypass sensing or construct new motion. A genuine known scope lets one bit encode a transferable distinction, rather than assigning separate predictions to possible requests. If the task family or real observer moves, this bound can change.
