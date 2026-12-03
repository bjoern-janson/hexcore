# The inlet-only replacement wins often, but can miss a nearby deadline

Exact transport across 770 connected labeled graphs and 15,040 ordered source/goal pairs shows that prohibiting immediate return is not uniformly beneficial. In the five-vertex grid at horizon three, hard no-backtrack loses to uniform in 1,400 pairs; the half-return soft rule still loses in 920. At horizon eight neither rule is worse in this small exhaustive scope. Do not extrapolate that cutoff to larger geometries.

The smallest negative witness is a four-vertex path. From node 1 the true goal is neighbor 2, while taking the other direction enters the branch through 0. For a three-move deadline the chance of receipt is 1/2 for strict no-return, 11/18 for the soft rule, and 5/8 for uniform; the forced extra excursion misses the short option. Yet exact expected hitting times in the same witness are 3, 4 and 5 moves, respectively. The better mean loses on an actual deadline. The reverse, favorable witness is also archived; all tested directed state supports reach absorption, but exact expected time was solved only for the selected witnesses.

The alphabet is a retained incoming port, not a learned persistent route. Every probability in the archive follows exact finite transitions with no future goal supplied to action selection. The gzip-like xz payload is a lossless raw result table. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `914ccd4f2c21b318cad4dd5730fffa262ec098d78ad9e964d4d1c051e98f7fb4`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
