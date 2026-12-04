# 834: Blind fixed-word choice reaches 5/6, not exact rewriting

For one hard four-site target, all 6,264 fixed pair/swapping words were matched to their best action budgets and exact output correctness on all sixteen actual stocks. A blind seed can choose among words but gets no input diagnosis.

| Maximum actual attempted operations | Best worst-case expected correctness | One fair bit |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 1/6 | 0 |
| 2 | 3/7 | 0 |
| 3 | 2/3 | 1/2 |
| 4 | 4/5 | 1/2 |
| 5 or 6 | 5/6 | 1/2 |

The input is chosen before the hidden seed; this is not a guarantee within each realized word. If the word is revealed before choosing the stock, each possible word has an actual failing input and the guaranteed exact success is zero. In contrast, a true local result can select a correct branch (820, 826); one actual third-site conditional exchange also reaches the hard table but adds coupling and exposes live prefix risks (833).

This is not a numerical LP claim: the optimizer proposes exact rational primal and dual weights; the verification checks both against all original candidate words and confirms equality. Any conservative monotone gate on up to three sites can be expanded into fixed pair moves/swaps by 819, so extending the safe local primitive list at those arities does not restore exactness. This study's numerical approximate ceiling is for the finite no-scratch word closure; [835](../835-native-split-use-scarcity-binding-relief-blind-seed-width/) separately proves a structural upper bound.
