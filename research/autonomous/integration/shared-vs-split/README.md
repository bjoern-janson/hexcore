# Integration checkpoint · Shared versus split relaxation

Question: can minimal persistent read/write units coexist on one actuator and share a readout, without confusing arbitrary programming with independent correction?

| Medium | Nondestructive pooled read | Can program any two-bit word | Rewrite one unknown-shared word in place |
|---|---|---|---|
| One passive lag; matched nested thresholds in the good scale interval | Yes, two amplitude queries | Yes, up to two common write pulses | No for the higher-scale bit, even composing the declared open-loop pulses |
| Two passive lag branches with independently shaped leading/trailing edges on one exterior actuator | Yes | Yes | Yes, selected rise/fall changes the ordering of which bank switches |

The shared-lag integration establishes two useful bits but conflates access: a pulse that can write the higher-scale bank erases the other bank's prior unknown value. More pulses cannot unmerge the lost distinction. Splitting relaxation adds one fading state, not an extra bistable memory or another actuator. The external pulse shape and quiescent wait now do work: 144/144 ordered tests of the supplied commands passed with recovery and 120/144 without it (descriptive). Preserving two bits, nondestructively distinguishing them, programming a known target, and preserving an *unknown untouched bit* are different outcomes.

[Shared-lag protocol](SHARED-PROTOCOL.md) · [Shared evidence](shared-lag.zip) · [Split-lag protocol](SPLIT-PROTOCOL.md) · [Split evidence](split-lag.zip). Run `bash run.sh` after separate extraction. The internal manifests retain frozen checksums. These are isolated deterministic model demonstrations, not physical measurements. Compare the [physical conventional dynamic-addressing experiment](https://arxiv.org/html/2607.24070v1): it uses individually responsive dissipative branches and signed net pressure with relaxation. The configuration here tests one positive exterior actuator plus a pooled flip sensor; it does not claim general novelty for dynamic addressability.

This is a forward integration checkpoint published during historical backfill. The two constituent study IDs will be linked in historical order rather than counted a second time merely for publication here.
