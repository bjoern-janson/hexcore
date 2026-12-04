# Minimum circulating support is a physical path cover, not a simultaneous peak

A token's completed services form one chain: it must really
return from each load and travel to the next before it starts.
Conversely each compatible chain is served by one token.
Connecting each predecessor to at most one successor and each
successor to at most one predecessor therefore gives the
standard DAG path-cover identity, jobs minus maximum matching.
See [fixed-journey scheduling](https://doi.org/10.1287/trsc.35.2.165.10135)
for the established analogy.

Exact token trajectories matched the standard calculation in
all 38,752 assay settings. With one travel tick and immediate
return, peak simultaneous occupancy undercounts material in
1,126 of 4,844 settings; real circulation uses fewer units than
site-fixed stock in 664. A one-tick release delay reduces those
circulation wins to 258. An actual depot start makes 1,785 of
the one-travel setups infeasible, rather than magically
prepositioning their first stock. Known schedules and any
initial prestaging are explicit assumptions; neither is a
solution to online uncertainty.

See [primary references](REFERENCES.md). Run `bash run.sh`
in the archive for the sealed replay.
