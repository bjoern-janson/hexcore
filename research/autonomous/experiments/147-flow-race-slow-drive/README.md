# A slow drive can replace comparison only by spending time and a known margin

One shared positive command drives two passive first-order branches of unknown gain and rate. A local threshold crossing wins a physically supplied one-shot mutual-exclusion grant. No estimator, branch labels or numerical comparison are needed on the successful control. No claim that the latch, ramp or threshold emerged by itself.

For a step, a single common threshold cannot select the higher gain on the whole half-step grid under adverse rates: it must be below 1 to allow the weakest winner, but for gains 4 versus 3.5, with rates 1 versus 2, making the slower high branch win requires threshold >24/7. This follows by comparing the two exponential crossing times. The frozen threshold step chooses correctly in 200/224 grid-rate cases.

A ramp H=min(t/T,1) changes the trade. While ramping, threshold crossing occurs between theta*T/g and that same quantity plus 1/lambda. A sufficiently large T makes the geometric gain margin exceed the worst rate lag. For this grid and theta=.5, T>56 suffices, with low threshold/capping conditions as in the derivation. At T=1,4,16,64, exact success was 204, 210, 220 and 224 of 224. But at T=64 worst grant arrived at about 33 time units; just 176 outcomes met 16 units and none met 4. T=4 had 210 correct by time 4. Two local calibrated samples plus a comparator are the prior stronger functional baseline (extra observation/communication but no long drive margin).

Waiting cannot guarantee an arbitrary continuum: at any fixed finite ramp the faster equal-gain branch is strictly ahead, so nearby gains favor the wrong fast branch. Exact test witnesses for every declared ramp and the step are preserved. In particular T=64 makes the fast g=3 branch win against slow g=3.125 even though it passed the coarser original grid. The improvement spends known gap, actual delay, controlled drive and a common grant. Typical finite accuracy is not a universal result or a predictor of which future task matters. Independent small-step integrations check the analytic timing; tolerance at floating near-equality was fixed after a strict numerical assertion rejected an analytically valid exponentially small difference, not a result change.

Run bash run.sh. Python 3 standard library.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `cc3e5d0bdbcd2b5e3c5099bd52306fc6b55edc06407a091309d1862f948f719d`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
