# 154 · A vacancy carries its own local proof

Study 153 required a forward window of (m+1) vacancies before a carrier hopped. Here every interaction touches just two neighbors. A vacant site carries a lower bound on how many consecutive vacancies follow it. Adjacent vacant sites raise the left site's lower bound using the one on the right. A carrier enters its right neighbor only if that neighbor certifies (m) more vacancies. The old carrier site becomes an uncertified vacancy. There is no timer, carrier identity, externally selected sensing location, or other controller.

## What survives

All 325 feasible clean starting occupancies in the frozen 4–8-site rings recovered under all serial bond orders, and protected states never left protection at any microstep. For one required empty site the worst recovery rose from five rounds with direct sensing to eight with the certificate; for two empty sites it rose from two to four. Once protected with spare vacancies, the direct guard cannot spend a full fair round without motion, while the certificate can be silent for one or two rounds respectively. At exact density, protection does not allow motion. Raw first-entry ranks and schedule witnesses are in `results.json`; a small oracle enumerates permutations independently of the subset DP.

For a finite closed ring, the certificate remains sound: a different carrier cannot jump across its tagged vacancy and into the interval being certified. A hop cannot invalidate a preceding certificate because that certificate would already have crossed the occupied source. If motion stalls, one guaranteed sweep propagates another step of certificate along each fixed empty run; if any direct guard could hop, then at most (m+1) sweeps without motion force a certified hop. The deficit argument from study 153 then applies to those actual hops. For one required vacancy, three local states (occupied, unproved vacancy, proved vacancy) are minimal only within the tested oriented, deterministic memoryless, binary, site-conserving forward pair rules: the sole productive binary rewrite creates adjacent carriers in a protected ring. No comparable lower bound is claimed for larger alphabets/tasks.

## What breaks

For one required empty site, 276 (reachable tagged state, safe insertion site, visited bond) triples admit a bad hop after an insertion that still leaves spacing legal. The direct guard refuses those same witnessed hops; exhaustive testing of its own corresponding occupancy sites found zero bad hops. The (m=2) frozen rings cannot fit another carrier while staying protected, so safe live insertion there was not tested; an explicitly stale restored state provides a separate counterexample at (m=2) (and (m=1)), saved in `stale-restores.json`. This is a failure of the interface promise, not evidence that the earlier closed-ring proof was wrong.

**Cost transfer:** extended sensing is replaced by local mutable vacancy state and real interaction time. The right to trust a tag comes from closed directed motion. The tag is not a broadly valid estimate of the present environment; rewrites or injection require a new validity mechanism. There is no inference of future demand or claim of general purpose computation. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `eebfbcc9bb00a7dc6f45d3e28e5b6d138aff9bb8b282504cf12a44354a5e4ac9`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
