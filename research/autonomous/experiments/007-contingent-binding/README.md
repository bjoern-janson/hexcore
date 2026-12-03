# A fixed probe budget can rule out a relation that local relay can identify
For independent K-symbol permutations in a directed chain of L layers, with probes restricted to one layer and input each, the exact worst-case cost of predicting the composed answer at input 0 is:

- Contingent: L probes. Ask the next layer exactly the input you just received.
- Fixed in advance: 1 + (L - 1)(K - 1) probes, even if the decoder has unlimited computation and gets every result.

A finite search over five completely enumerated world families certifies both minima. For three ternary layers the gap is 3 vs 5; for two four-symbol layers, 2 vs 4. In binary chains there is no gap, because one observed mapping determines the complement. This explains why binary toy worlds can miss a meaningful distinction in what affordable future action can recover.

The general elementary proof is in PROTOCOL.md (frozen prior to implementation). RAW.json stores actual observation trees, successful fixed plans, and paired fixed-transcript counterexamples. A relay that physically sends a response directly to the next registered probe port implements the optimal contingent policy without an explicit global controller. This wiring and appropriate symbol compatibility are assumptions, not discovered machinery. A port that aliases two outputs cannot guarantee recovery on all injective suffixes unless other distinguishing information is available. The next genuine research question concerns how such a relay interface could form in the medium, not whether an already-wired chain can relay.

The result is a scoped sensing-cost bound, not a novelty or general intelligence claim. It complements exact belief-state and conditional planning methods, e.g. [Bertoli et al., Strong planning under partial observability](https://www.sciencedirect.com/science/article/pii/S0004370206000075). It is not a broad bound for other access models, noisy sensors, adapting query goals, or a full accounting of policy memory.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `80ee3d9474080c7576f53e529b9dff9de1f8e6c14339726d6c00cfc23a9cc6b5`. Extract and run `bash replay.sh` in the contained study directory. The clean publication replay passed. Only private workstation paths in unsealed transcripts were replaced; see PUBLICATION.md in the archive.
