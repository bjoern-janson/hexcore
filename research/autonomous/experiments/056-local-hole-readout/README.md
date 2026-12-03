# Naturally supplied hole readout
A physical path can execute a stable nonlinear operation with no phase reset, using one local bit over several repetitions and a tiny temporal decoder. In the recurrent sandpile path, states form a cyclic counter of size N=n+1. Each local site is empty at exactly one residue. An equal-dose two-grain query advances by the sum of its physical port weights. At N snapshots:
- a generator visits each state once and the site is empty exactly once;
- a non-generator either never visits the hole or visits it gcd(shift,N) times.

So the decoder “exactly one hole” yields the generator predicate from any initial phase or previous query. The original, cheaper sticky “ever empty” decoder was falsified in an independent physical unit test and is recorded as a negative; on the n=5 witness it makes 10 false-positive site checks of 120. The revised detector has three live states (0,1,≥2). Fewer than N samples cannot separate any two shifts via any fixed decoder that is correct on all phases: the all-occupied transcript is available from every shift. At N, every two generators have exactly the same observation words and all non-generators still share the all-occupied word, so the exact two classes are tight.

At n=5, physical port weight pairs (1,3) and (2,4) implement OR over the declared input bits. There are also four n=5 layouts giving a nonlinear output with all four offsets nonzero, so this need not be a trivial no-op detector. Independent physical replay tested all recurrent starts and every observer site for the first available witnesses through n=14. The smallest witness takes five actual extra two-grain calls and up to 45 topples after the first snapshot; it reproduces the simple arithmetic predicate gcd(q,N)=1 exactly. There is no learning or context-dependent gate change in this full-group experiment. The gain is a precise construction and lower bound for the observation interface, not use of an arbitrary preprogrammed sensor truth map.
Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `36b96df1d0d5b5d26ec21b64dd86c7683dce15836fe099332e331637e0acfb70`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
