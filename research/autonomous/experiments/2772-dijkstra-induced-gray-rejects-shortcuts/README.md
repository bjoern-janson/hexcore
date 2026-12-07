# Study 2772: One more bit rejects shortcuts, not every false update

Minimum-width induced Gray cycles for 10, 12 and 14 legal states require five bits. An exhaustive four-bit path enumeration and an independent search over four-bit vertex subsets both find maximum induced cycle length eight. Constructive five-bit witnesses exist for all three sizes. This is standard unit-distance error-checking coding, in the lineage of [Kautz's 1958 paper](https://doi.org/10.1109/TEC.1958.5222529).

On the same 2,528 real updates, five-bit induced cycles preserve one-bit writes, eliminating all 3,584 original uncommanded shortcut outcomes. Yet identical passive readout cannot detect the two errors that land on the legal adjacent states: 2,528 forward and 2,528 backward. An appended physical parity bit rejects all single-bit corruptions instead, but every ordinary update now requires two coordinated bit flips. Both uncoordinated intermediate orders expose an invalid state. No claims are made about hard real-time electronics or fault distributions from exact enumeration.

Passive decoders distinguish code validity, not whether an allowed transition really occurred. Something independent would need to certify the real action or timing. More nominal space can help, but does not produce that causal evidence.
