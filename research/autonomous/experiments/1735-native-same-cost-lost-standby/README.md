# 1735 · Equal old work does not buy equal standby

**Verified residual loss at exactly matched old cost.** With two physically tagged old bodies, a real installed support blocks access to one branch of a two-lane transport. A second lane still delivers the old job in four body moves. Installing the support costs one move whether done early or after actual old closure, and the same bay is occupied when the unknown late role is revealed. All shown cases compare five old/setup moves against five. No route is chosen using the eventual late role: a single actual old terminal placement must support either request, or the pair in either order when specified. The two paths enforce occupancy and leave the other body in place.

| Real late layout, one budget per role | Equal-cost settings | Early install supports either | Install at old closure supports either | Options lost by equally cheap early install |
|---|---:|---:|---:|---:|
| Separate outlets, one move | 10,000 | 2,930 | 5,543 | 2,613 |
| Separate outlets with a disconnected-from-bay seam, two moves | 10,000 | 7,710 | 9,435 | 1,725 |
| One physically shared outlet, one move | 10,000 | 5,220 | 8,154 | 2,934 |

In the last row, all 8,154 wait-and-install successes allow either single late request. None allow both in either order while keeping the first body delivered, because it physically occupies the only outlet. Independent ordinary two-outlet requests do not exhibit that conflict. The genuinely added unused-outside-bay seam reduces, but does not erase, the early-closure penalty.

Separately, when actual late routing needs the bay itself, leaving the mount there knocks out 3,892 configurations at a two-move late budget even after deferred installation. A genuine withdrawal of the same installed object into a separate outside pocket takes one step once; it is not included in the stop-free main comparison. It recovered zero at the original 1/2-tick limits; diagnostic relaxation to three recovers 4,780 relative to leaving the early mount fixed. Those gains do not keep the bay clamped, require the independent pocket, and combine a different late physical regime with extra late time.

**What moved.** Bypass service preserved the old time but not the physical distribution of reachable completion states; neither has anything to do with inability to compute the correct action after the cue. Taking the commitment later can protect options without predicting which one matters. This result is exact for the finite enumerated directed layouts, no novelty or broad empirical claim.

**Replay.** Frozen protocol, explicit edges, occupancy exact paths, raw results and independent repeated-action verification across 234 reported completion states are included. Run `bash replay.sh` (Python 3). Study 1734 supplied the equal-service bypass question; this study uses a separate two-tag substrate.
