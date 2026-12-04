# 669. Concurrent local coverage race

Separately correct local checks do not necessarily compose. Two grains can each truthfully rely on the other and then both leave in the same event. Replay: `bash run.sh`.
