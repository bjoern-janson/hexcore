# Study 1509: six settings are enough, and five never are

The fixed paired cascade of study 1504 computes C′ = C XOR (A AND B) and E′ = E XOR (C′ AND D). In the stated raw-input, authentic-readout model, any fixed affine circuit gets at most 18 of 32 complete paired answers right; with at most one binary AND of affine inputs, any such circuit gets at most 24 of 32; two evaluations attain all 32. One reusable physical module may execute both evaluations, but cannot bill them as one. This is a result in ordinary XOR-AND multiplicative complexity, not a superiority claim (see [NIST circuit complexity](https://csrc.nist.gov/projects/circuit-complexity)).

## Six-setting hand check

Hold C=E=0. Observe both outputs in these six settings:

| A B D | C′ E′ |
|---|---|
| 0 0 0 | 0 0 |
| 0 1 0 | 0 0 |
| 0 1 1 | 0 0 |
| 1 0 0 | 0 0 |
| 1 1 0 | 1 0 |
| 1 1 1 | 1 1 |

XOR the two-output words on each of two squares: vary A,B at D=0 to get (1,0); vary A,D at B=1 to get (0,1). They share two settings. Every affine term cancels on each square. A circuit with at most one AND has outputs of the form (L1,L2) XOR g(r1,r2) for the same AND result g and one fixed two-bit vector r. Any square's parity is 0 or r. It cannot produce the two different nonzero parities above.

For any five distinct inputs, their augmented affine rank is at least four: an affine plane has only four points. Rank five admits arbitrary affine interpolation. At rank four there is just one dependency, a four-point affine plane (nonzero even dependence must be length four because settings are distinct). If its paired parity is zero, affine interpolation still suffices. Otherwise there is a product of two affine forms with parity one on that plane; supply the observed two-bit parity as the coefficient of that same product and interpolate the remaining affine outputs. Thus any five observations, and any smaller subset, are consistent with a single-AND circuit. Adaptive selection cannot change this: along the true transcript any matching single-AND circuit gives exactly the same observations and induces the same queries. The verifier independently checks all 201,376 five-setting shapes and the existence of the needed parity form.

If only the last output is readable, the minimal degree-at-most-two refutation needs eight settings: C=E=0, XOR E′ over all choices of A,B,D. The result is one. Globally, the 16-dimensional degree-at-most-two evaluation code on five bits is self-dual (all basis-pair parity inner products vanish, and the rank is 16). Its 65,535 nonzero masks were enumerated; smallest weight eight. Hence no smaller scalar observation set separates this truth table from all degree-at-most-two outputs. The verifier finds 256 minimal scalar certificates and 4,608 six-setting paired witnesses of the two-square form. Fixing A, B, or D removes the refutation because an ordinary single-AND circuit suffices in those actual scopes. Fixing C or E does not remove all witnesses.

Neither small diagnostic is robust to a wrong read: eight of the twelve possible one-bit changes to the chosen six-setting table make it consistent with the null. A reader or selection mechanism given the missing nonlinear information can fake full output from an otherwise affine transport. The result certifies necessary nonlinear evaluations *somewhere* inside the tested input/output boundary. To localize them, test actual intermediate C′ and separately drive the final stage with a genuinely supplied C′; do not infer location, emergence, or learning superiority from this end-to-end check alone.

Reproduce with Python 3, xz, and Bash using `bash run.sh`.
