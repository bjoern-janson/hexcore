# Route deadline assay
Neutral changes (safe rewirings that preserve the old full map) remained useful after accounting for search time, full-lap validation, and undo. There is no gain while budget only supports one attempt. On both shapes neutral drift is much stronger than strict acceptance by the longest declared deadline, and stays close to blind acceptance, without committing the incorrect other rotation between trials.

| Total blocked ticks | Theta strict / neutral | Figure eight strict / neutral |
|---:|---:|---:|
| 32 | 2.42% / 2.42% | 1.13% / 1.13% |
| 64 | 6.12% / 6.78% | 2.32% / 2.85% |
| 128 | 10.45% / 14.36% | 4.70% / 5.93% |
| 256 | 14.17% / 22.73% | 6.91% / 11.16% |
| 512 | 15.88% / 29.19% | 8.37% / 18.50% |

Same fixed local first-encounter offer distribution, neutral starting sites, edge maps and task targets as prior assay. Budget tickets include first/second mutations, physical probe wall time, full-lap validation and required undo. Must reserve 26/28 ticks before starting new trial (known conservative bound), no peeking at offer or future results. Trials interrupt service; results are not service uptime. Old function equals identity by setup; at each accepted step it is still identity or target for the neutral arm, while blind may also retain the wrong rotation. All arms get the same one-lap detector to establish correct stopping. No-search never matches the novel target in this setup. No worst-start guarantee (some physically reachable turn classes cannot deliver an operation for particular transport labels). Prior oracle reach ceilings 32.26% and 32.70% not a time-matched comparator. Exact outcome numerators are divided by `declared_case_count * offer_degree ** blocked_ticks`. Relative scheduling and policy differences do not imply general emergence or performance on hardware.

Reproduce with Python stdlib: sha256sum -c MANIFEST.sha256; python3 -m unittest -q; python3 assay.py > replay.json; cmp results.json replay.json.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `d3f5859f8345b5a3e3423234d0aef7ec0b08268f8fa8d2c59e4bda38759f188c`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
