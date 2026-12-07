# Study 2793: Waiting to hold can preserve more old work

Two old asynchronous jobs leave real payloads in two latches. Later readers can borrow one physical holding resource without moving either already-due next write past deadline. One already-owed incumbent interval may block that shared reserve.

Across 8,748 scenarios no-hold reuse serves 6,480 real reads. Immediate first-contact reservation reaches 7,211, while waiting until the latest feasible instant reaches 7,318 and matches exact per-world optimum in every scenario. The two tie orders give the same pooled results. This is not a general scheduling claim: there are only two candidates, and the one-tick permitted slack means every useful shortest hold lasts two ticks. The verifier checks actual occupied ticks rather than treating shared ownership as a free promise.

Ordinary just-in-time allocation explains all gains. Taking a reserve before it is needed can turn an optional hold into contention. No new controller or distinctive adaptive mechanism is established.
