# Replay amendment for 1638's preserved first runner

The clean pinned replay through study 1640 first stopped at 1638. The archive's historical first-attempt seal pointed to the then-current `run.py`; that exact version was preserved as `first-attempt-run.py` after correcting the board delimiter before substantive cases ran. Fresh archive execution already separately checks current source and raw output. The generic verifier instead checked the historical hash against the corrected runner, giving a seal error.

The verifier now redirects only that specific study, seal and target to the original archived file, and checks its actual digest. Both scripts, both sealed revisions, raw evidence and publication remain byte-for-byte unchanged. No historical hash is skipped. See [the retained initial clean-check failure](164-initial-replay.txt).
