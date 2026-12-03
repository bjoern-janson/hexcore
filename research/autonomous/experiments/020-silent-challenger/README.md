# The exact price of a one-bit challenger-only watchdog

Let H be the tick horizon, m rival ports, and L = D+1 the length of the window allowed by the worst-case D wrong-tick delay. A persistent change can select any rival, and all free evidence is identical; false commitments in the no-change world are forbidden. On the all-negative branch, every full L-tick window must contain a query to each of the m ports. Conversely that coverage suffices. Any schedule's query slots must therefore put at least m queries in each such window. Assigning the queried slots to rivals in cyclic order converts the latter condition back into correct labeled coverage.

If H<L, no query is needed (the horizon itself fits in the delay tolerance). If H>=L but m>L, this guarantee is impossible. Otherwise write H=qL+r. The minimum number of queries is:

    q·m + max(0, m+r−L).

Proof: q disjoint full windows force at least q·m. The last of them and the final L-tick window overlap in exactly L−r slots, so the two require at least 2m−(L−r) distinct queries; combine with the other q−1 windows. Achieve both lower bounds together by repeating L−m empty slots then m queries, assigning queried slots in stable round-robin order. Every full window has exactly m probes. A symmetric-state DP with a labeled witness and exhaustive search of all small schedules confirmed these results.

At H=96, three possible challenger ports, and tolerances D=4/8/16/32, challenger-only minimum queries = **57/30/15/6**, vs **19/10/5/2** full diagnostics. These happen to attain the summed per-rival lower bound on this horizon; this is not universal. E.g. H=8, D=2, m=2 needs 5 checks while separate optimization claims 4. At H=4, D=1, m=3 even querying every tick cannot guarantee it. Conventional strict regular spacing takes 96/32/19/8 at those four H=96 budgets; conventional block round robin attains the exact frontier. This is a finite worst-case accounting with a single persistent change, reliable addressed ports and zero false corrections. No mechanism for sensing silence or generating timing is claimed.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `a99f2ff9fd60738eadb1ebaf64738f6dd4b53f452c3c5013c21d4f32c73abebb`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Only private workstation paths in unsealed transcripts were replaced; see PUBLICATION.md in the archive.
