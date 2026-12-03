# An age mark preserves two-bit parity, not a general future option

Independent fair old bits, copy map independent of their values. Observe old copies without source labels; the decoder may know the distribution of the map, but not its realization. Comparing exact Bayes total variation for a requested balanced binary function, there is a sharp universal classification:

- One source: both balanced queries retain the full source-labeled score.
- Two sources: only XOR and its complement (2 of 6) retain the full score across all copy-map distributions. Seeing both 0 and 1 among labeled-old copies certifies XOR=1 and attains the full-source TV, which is exactly the probability both sources survive.
- At three or more sources, no balanced query has that universal guarantee. Exhaustive signed-likelihood test confirmed 0 of 70 at three and 0 of 12,870 at four. Universal here is over all admissible copy-map distributions for a fixed query. This does not rule out tailored passive retention for one known, structured copy process.

Proof: erasing source identities can merge observations of opposing signed likelihood; same-sign merges preserve the absolute likelihood sum. Supported old values classify a partial assignment as empty, all 0, all 1, or mixed. Any two assignments of the same type can yield a common observed word by duplicating each value enough and reordering copies. For m>=3 the number of mixed full assignments, 2^m-2, exceeds half of all assignments. Therefore a balanced f must differ on two mixed full assignments. Choose two copy maps that take those assignments to the same word. Since every bit survived, the full label identifies f exactly. The overlapping words of opposite f show strict loss after erasing source identity. The two-map mixture is fixed independently of the bits; it is an existence counterexample, not an adversary choosing a map after seeing the bits. Claims are for equal-prior decision TV, not arbitrary utility or confidence.

**Physical order alone is insufficient even when everything survives.** The nondecreasing maps `u,v,w,w` and `u,u,v,w` can both emit `1100`: from `110` (even parity) and `100` (odd). Choosing the two maps independently with probability 1/2 produces exact TV 3/4 with only raw/age (87.5% Bayes accuracy) vs TV 1 with true map. Count of ones is already in the word and cannot restore identity. Knowing one representative per source would restore it, but that is an oracle supplied metadata, not an acquired physical capability. If physical geometry guarantees one ordered copy per source, orientation is already supplied by that geometry.

Implication: preserving a bit and preserving its future use are separate. If the future request family is unspecified, a lossless compression claimed from one successful query cannot be assumed safe for another. This is an instance of [comparison of statistical experiments](https://doi.org/10.1214/aoms/1177729032), with a concrete exact result for copying; no claim to a new general theory. No physical realization of the ordered witness in the voter medium was claimed.

Replay with Bash and Python 3 standard library: `sha256sum -c MANIFEST.sha256; bash run.sh; python audit.py; sha256sum -c MANIFEST.sha256`. All 12,944 failed balanced functions include independently checkable opposite-signed partial assignments and concrete copy maps.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `f8c7743505e794f2693c4f19d1e932b2bff493b4dd64d49e3ef675ea0d507f64`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
