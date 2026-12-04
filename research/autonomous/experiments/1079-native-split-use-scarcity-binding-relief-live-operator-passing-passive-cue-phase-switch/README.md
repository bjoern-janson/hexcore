# Flipping a cue interpretation on real failure does not reliably pay for its own switch

With true repeated phase changes and no added switch
cost, one phase bit toggled by actual service failure
beats the no-receipt controller in 75 families and loses
in 25. Paying a real prep tick when switching changes
those counts to 61 wins and 57 losses. Waiting for two
failed services gives 71 paid wins and 47 losses. The
ordinary frozen map or private random choice between
two prepared maps each wins 74 and loses 26 in that
matched regime. These are exact expected completions,
not guaranteed real episode traces.

Actual failure does not diagnose a wrong cue: it also
comes from missing physical readiness, pressure, or
an independent novel role. A true regime-aware upper
bound is reported, not supplied to the heuristic.
Use `bash run.sh` for the forty-episode distributions.
