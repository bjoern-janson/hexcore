# 713: Actual completion can end pulling without a clock, but cannot undo in-flight work

The local stopper removes a guessed end-timer and recovers late starts. It does not prevent duplicate work already dispatched or repeated effort against an unreachable path.
