# A held pulse did not fix asynchronous readiness

With synchronous physical contact, pulse, expiry, latch and
tether all guarantee 2,739 of 5,994 paired cases. Sampling at
even ticks reduces the figure to 2,704; odd sampling gives
2,727. None of the tested one-slot holding arrangements restores
a single extra robust case over the bare pulse. They preserve
evidence but cannot provide the missed opportunity to act.

Independent counterfeit events lower the correct holding score
to 2,698, 2,692, or 2,704 depending on the sampling phase. The
first rejected analysis tied one false pulse deterministically
to one world and accidentally supplied an identifying cue; the
archive retains it as an amendment. Longer holding was not a
substitute for either timing or authentic physical distinctness.

Run `bash run.sh` inside the bundle for byte-exact replay.
