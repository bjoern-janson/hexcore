# 605. Native signal hold

Receiver-side retention avoids recurrent emission while the held value is valid, but cannot preserve correct current service through a missed change. A level read can restore correctness after reconnect even when a silent edge wire cannot. Replay: `bash run.sh`.
