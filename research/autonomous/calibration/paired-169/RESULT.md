# Paired consolidation 169: whole-site release is identifiable from ideal live inflow

| Frozen comparison | Retrospective: old unit grids | Forward: new weighted elongated grids |
| --- | ---: | ---: |
| Initially connected layouts | 1,820 | 1,375 |
| Candidate actual split-release moves | 10,676 | 11,208 |
| Exact safely connected during the lift | 5,938 | 5,278 |
| Disagreement using whole positive site inflow versus full source flow | **0** | **0** |
| Initially above service floor; stays connected but drops below floor | Not applicable: all initial unit layouts are below this absolute floor | **12** |
| Smallest observed positive normalized bypass margin | 1/3 | 1/7 |

The retrospective arm re-evaluates the old physical geometry of [1683](../../experiments/1683-native-live-service-redirection/README.md) and [1684](../../experiments/1684-native-local-bypass-certificate/README.md), not synthetic analog labels originally measured there. Every ordinary conducting contact receives unit weight. The new cohort assigns three fixed positive conductances to a larger geometry. Both arms share the same exact solve and limits; measured wall times 0.52 and 0.67 seconds (ceilings 90 CPU / 120 wall seconds). Independent star-mesh elimination verifies 114 and 42 separately stepped examples. Raw port counts show 11,402 vs 11,884 incidence observations over 7,095 vs 7,002 candidate sites, plus contemporaneous access to total terminal current. No measured margin below 1/16 appeared here, which cannot overcome the arbitrary weak-path foil of [1689](../../experiments/1689-native-live-resistor-release/README.md).

**Why the test applies even with several simultaneous incident edges.** Positive currents into a candidate with voltage v are crossings of the strict high-side set {x: V(x)>v}, whose total exiting current equals the source injection when 0<v<1. If there is a path avoiding the candidate, it crosses that set through another edge, whose drop is strictly positive even if the arriving vertex is at the candidate's voltage. If the candidate separates the terminals, every source-to-terminal flow decomposition uses it and its positive inflow equals the full service current. At a boundary voltage 0 or 1 an interior site's harmonicity forces zero positive inflow. Net node current is always zero, not the observable. This extends the *binary* exact diagnosis to physical site release, not the single-edge result for quantitative post-release conductance.

The proof uses established potential and current conservation, not a new electrical law. The structural contribution is to reconnect an archived local-guard negative with a genuinely different physical readout: the field can replace a remembered route when its observation assumptions hold. No sensor is shown to form autonomously and no research allocation change follows.
