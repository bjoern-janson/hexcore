# A private physical pulse can replace a full fresh random draw

A genuine pulse at any fixed rate strictly between zero and one
can select offer versus advance directly, with no retained
controller bit. A toggled real latch is not necessary and can
be slower. On the six-outlet line at rate 0.1 and 24 post-pickup
ticks, direct private pulses give about 85.6% guaranteed
completion across moving roles versus 72.3% for the toggled latch
and 53.3% for redraw on a pulse. Expected pulse availability is
2.4 in that clock window for all three.

A pulse that the role can see before movement gives no such
progress if the action is otherwise deterministic. A public
pulse plus hidden fresh choice on those events still works,
but keeping the choice public defeats it. Conditioned on
the actual past, a positive uniform chance of one genuine
progress step suffices for eventual success. This is a true
entropy/timing requirement, no predictor or separate bit
estimator. Fused actual contact still gives a guaranteed tighter
deadline. Use `bash run.sh` to verify all exact probabilities.
