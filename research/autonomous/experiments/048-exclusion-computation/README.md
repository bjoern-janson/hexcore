# Exclusion computation cut
A uniform exclusion rule readily reads as an exact nonlinear gate when input and output are tightly timed. That is not yet a callable operation. In every enumerated ring background (n=8,10,12), the adjacent two inputs at t=1 produce one of two nonlinear maps at the chosen port: the output is (x\land\neg y) when the third cell is empty and (x\lor y) when it is occupied. No baseline shift or three-input linear XOR gives nonlinear tables. The exclusion rule supplies the interaction; an observation or truth-table fit does not invent a gate.

- Move the second input one position away: **none** of the single-tick tables is nonlinear, at the same observer on all matched backgrounds. Allow two ticks and half are.
- At n=12, only 392/1,024 of the t=1 nonlinear moving-observer tables agree at held-out t=5; the fixed observer at port 1 agrees for 226/1,024. Timing agreement is far from universal.
- Resetting the input ports and retaining the rest of the medium for another query at n=8: the exact old full truth table survives **124/256** prior-query histories. It survives **116/192** histories whose original table was nonlinear. Per-point agreement (776/1,024) overstates reliable reuse. Each second write changes the two input ports; these are not passive observations.
- Burn-in at n=12 followed by clearing both input ports increased t=2 nonlinear prevalence 768/1,024 to 1,024/1,024, while collapsing distinct offered backgrounds from 1,024 to 189. This partly relies on 562 externally erased port particles across backgrounds and is not task learning or preservation of individual functions. Same t=2 map as originally only 545/1,024.

All background draws are exact and unconstrained except reserved input ports. Consistency checks compare independently coded per-particle and bitwise traffic transitions for every state at these ring sizes. One state bit per site, uniform update, local observation slot and external synchronization are charged conceptually; input convention itself changes particle number, an open confound for subsequent assays. Next test should hold particle count constant and remove the timing reference, not select favorable backgrounds.
Reference and known model: H. Fukś, https://journals.aps.org/pre/abstract/10.1103/PhysRevE.55.R2081 .
Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `d3d36e7bc1b9878dfe82c6ebaea11d162d80fda32e38706af9f64b682abfc2cf`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
