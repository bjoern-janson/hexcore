# Two pulls restore reach, not necessarily affordability

On two fixed labeled failures from Google DeepMind's [Boxoban level 70](https://github.com/google-deepmind/boxoban-levels/blob/78011d8c86ad423bfb2e1005012393b4c3c24409/unfiltered/train/000.txt), neither no-pull nor one-pull reachability reaches the exact requested endpoint. Two real pulls suffice for both in the unlimited-work quotient. The reconstructed paths cost 109 and 150 work. This does not exclude other two-pull paths at 100 work, or establish that two pulls suffice on other boards.

Zero-pull components exhausted: 11,700 and 12,298. Further one-pull components exhausted: 32,435 and 33,383. The independent literal checker applies every walk, push, and local pull with the original geometry, labels and costs. Run `bash replay.sh` (Python 3, C++17 and SHA-256 tooling).
