# 2150 · Keep the result and the option to restore either source without keeping both records

There are three genuinely different future tasks, unknown when encoding: read the actual product if both originals are gone; reconstruct X if Y survives; or reconstruct Y if X survives. For length-n truncated polynomials over a field of size q, the exact smallest persistent **alphabet** for doing all three is
[
q^n+n(q-1)q^{n-1}.
]
For (n=3,q=2), that is **20 states, or five fixed bits**. Output-only and one-side-reconstruction-only each need three, and concatenating those straightforward records uses six. One joint record shares some of the information, but cannot collapse to the size of either task alone. This is a storage result, not a claim that producing or interpreting the record is free.

**Lower.** Different products require disjoint code symbols, since both originals might be gone. For result zero, fixing actual X=0 leaves all (q^n) possible Y values, so that one output alone needs (q^n) symbols. For nonzero result (z) of valuation (v), fixing (X=t^v) leaves exactly (q^v) compatible Y values that must be distinct for recovery. There are ((q-1)q^{n-v-1}) results of valuation (v). Summing those physically unavoidable classes gives the bound.

**Constructive shared record.** For zero product, store the true coordinate sum (X+Y) in its result band. For nonzero (z), the operand valuations a,b sum to v. Strip the leading zeros and treat the units modulo (t^{n-v}). Given a surviving operand and z, division by its known unit recovers the other's low unit coefficients and valuation. The still-unknown high tails have lengths b and a respectively. Store their sum in a (v)-coordinate band with zero padding; with either actual side, subtract its own known tail. Separately pack the result bands using their literal sizes. This meets the lower bound without a table of all input pairs or knowing which request will occur.

Every code symbol was actually used across 11 field/size settings, including nonprime F4. 13,102 exact surviving-side decodes and 6,551 independent literal output-fiber checks replayed. Rating of actual resources: conventional polynomial products, encoding/packing, and later unit division are further work; a side-recovery request really requires the actual surviving factor. This is a bounded option-sharing construction rather than a new tensor rank result or an inference about actual Sun/OpenAI claims. [Earlier product-only retention test](../2149-native-sun-asymmetric-release-products/). Reproduce with `sh replay.sh`.
