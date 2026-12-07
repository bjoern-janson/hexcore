# Study 3014 — A local arrival interlock preserves passing without knowing the bodies

At true stock three, the predeclared rule accepts if the payload arrived through the cross tie **or** the other delivery port is already held. It solves all 24 connected/no-unrelated-holder cases by H8 with no forced manual acceptance and holds every actual delivered payload. Missing the real opposite-port signal kills all 24; a true one-tick delay or just actual opposite occupancy instead of latch identity still suffices in these tested routes, so a separate latch-specific sensor is not required here. Ordinary fixed rule 6 ties; no benefit relative to the same conventional mechanical interlock. With the unrelated middle holder, the rule preserves the six geometrically available cases per allowed holder. It cannot restore a disconnected or hardware-starved plant.

The two physical signals replace a route-level explicit deferral choice using actual route orientation and true cross-port coupling, not identity, prediction or broadening a promised older customer's obligation. No recurrence or guarantee beyond the tested geometry and contacts claimed. It remains two needed physical cues: orientation alone never finishes these automatic-only tasks. Exact independent finite physical replay spans 27,648 local rule/latency/stock cases.

Run `sh replay.sh` (Python 3 only).
