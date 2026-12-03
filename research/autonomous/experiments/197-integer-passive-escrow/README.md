# 197 · An escrow buffer can defer commitment, but it does not remove every controller obligation

Study 196 failed when preparation flowed into an irreversible receiver. Here the preparation can deposit charge into a small real buffer instead. A separately evolving one-unit sink commits only once the buffer reaches a threshold. Trapped and reversible buffers are compared, holding actual charge balance and capacity at every step.

At the two targeted reloaded masses, a **two-unit** escrow still commits a false result: the preparatory flow can fill it and trigger the sink. With a threshold of three or four, a trapped escrow holds that two-unit packet without committing. A controller using observable current buffer/sink amounts can now find a correct policy in **both** target classes within three pulses, where the direct connected receiver failed. Threshold-four reversible escrow also serves the higher-mass case in two pulses. On the other hand, reversible threshold-three escrow can backfill from the rest of the medium and trigger a false commit. A buffer label alone is not protection.

No tested blind escrow policy recovers either target; the external staged preparation from 195 remains simpler as a blind program, at the explicit cost of connecting the receiver later. The escrow option trades that installation switch for real structural storage, an allowed discharge threshold, and a measured conditional choice. It does not merely relabel an already delivered result. No energy is created and there is no general clockless controller claim. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `c004d54e51da49232a6bd60f1538fc4490edf48e015363aded25d99d62e84214`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
