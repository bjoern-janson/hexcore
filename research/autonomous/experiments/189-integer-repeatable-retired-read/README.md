# 189 · A working physical read need not be repeatable

After the one-bit writer has been retired to a fixed threshold, a later pulse still reports some histories by actual transport. But this is a physical intervention, not a read-only archive.

With the retained four-site example, the same one-unit inlet read gives these successive responses for the two original histories:

| Read | 01011 | 11010 |
| --- | ---: | ---: |
| 1 | 0 | 2 |
| 2 | 0 | 0 |
| 3 | 2 | 0 |

The second read is silent in both and the third reverses which one emits, though no reader-side state is propagated to the model. The same schedule of nominal requests sees different charge states. None of the tested fixed pulse-and-bond queries had any history pair robustly distinguishable on all three observations **individually** without retaining a transcript. Ten query/family combinations separated some histories on the first read; every one lost at least that separation by a later read. Keeping the original hysteretic writer installed instead of retiring it did not rescue this metric.

This is not only a problem of a fixed sensor position. In the same fixture the first probe changes the full-state equivalence and loses four formerly disjoint history pairs: they now share an actual possible physical state after re-settling. The whole observation envelope cannot gain back an old overlap under the same state-only input. A receiver that retained the transcript can of course maintain information absent from the damaged medium, but that is new storage, not evidence of physical reuse.

Each read adds genuine charge and runs real transfers; no restoration mechanism or boundary-generated side information is hidden in the interface. These are three-read finite tests, not an impossibility theorem about all possible adaptive query sequences. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `2c18b2ddbcdf95044d57cc29012861175611205031463ce3a84a296c18c5a6ea`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
