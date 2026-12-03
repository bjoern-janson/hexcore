# A truthful grant is not a commitment

A receiver can truthfully issue an open-slot grant and later be unavailable when the carrier arrives. Both a pushed report and a returned query have exact pairs of availability tapes with the same grant and later opposing outcomes. They remain identical through the sender's launch and differ only at the eventual receiver time. This is not a sensor error or a statistical estimate.

Reserving one physical slot at issue changes the admissible future. With path length D, either type of grant must cover D signal steps back to the sender plus D steps of the actual payload, plus any extra start lag. If coverage is counted from the issue tick inclusive, the last arrival at issue+2D+lag needs a lease of at least 2D+lag+1 ticks; expiring exactly at arrival loses the promise. Receipt can release the slot early. The model's separate revocation test removes the guarantee immediately, even when nominal lease length is large.

Protection has an opportunity cost: a true competing request can be delayed during held capacity-ticks, even on an otherwise open endpoint. The exact quotient preserves grant and arrival bits and ranges over all other bit assignments; small-tape exhaustive replay checks that reduction. All signal and payload movement is charged separately. This establishes finite conditional success after a real grant, not automatic availability on every environment tape. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `63a914b5bb9e7a6c66639f0da0eb9c06cddac6f56de037fb2c5ae4d7f1cb3b13`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
