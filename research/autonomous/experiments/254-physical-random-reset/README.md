# Physical noise does not erase the previous courier position

On a line of length L with fair independent local jostles, moving one contact inward from the previous branch yields only a 1/L chance that the next visit reaches its peer. Waiting for the peer consumes L² expected physical moves including the one-step repositionings. Explicit centering gives conditional peer chance one half, but costs L/2 moves before every decision; expected moves to the peer become L²/2 + L. At L=8 that is 64 versus 40. A directly addressed deterministic cyclic traversal needs eight physical contacts and has a deterministic next destination. This is a geometry and timing comparison under the model, not an actual implementation timing estimate.

Mirrored persistent starts or local bias can maintain stationary left/right symmetry without conditional fairness. With an away-from-previous up-step chance one third at length eight, the one-step start flips to the other branch with probability 1/255; a centered start raises it only to 1/17 because that bias is still present. Resetting location alone does not reset a noise law contingent on previous branch. Zero away motion produces no peer service.

The exact absorbing-chain work and observation probabilities are verified against the recurrence and known unbiased/biased closed forms. A random transport may replace a stored cyclic instruction, but it does not remove physical geometry, work, conditional entropy requirements, or worst-case schedule risk. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `2d238ae5ed8bc313410b79ddd15115f8d32a2929ded0b9a15aae605bd51461d8`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
