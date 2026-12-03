# 171 · Uniform local reporting keeps some memory but loses the usable pooled signal

Study 170 used a fixed physical readout bond. This ablation removed its index and applied the same rule to every bond: a neutral swap is allowed only if its immediate neighboring bonds would still have differences below two. On a settled configuration, no such swap can start a dissipative cascade; this invariant holds under any sequence of admitted swaps. No additional state, global delay, or chosen query is used.

The always-on rule preserves 1,939 same-dose separations in whole-state observation across the 24 declared parameter families, but **not a single one** is distinguishable by terminal recurrence of pooled exchanges. Measuring exactly where exchanges recur still gives zero same-dose separations. This is not equivalent to unrestricted mixing (which leaves no whole-state distinction either), and it is not merely poor observation of the original fixed site. With the new rule, the familiar LLLLR/RLLLL pair from 170 enters the same physical three-state component. The strongest installed fixed site's pooled signal separates 7,289 same-dose pairs across those matched families; that installation does not count as emergent recruitment.

Applying the uniform swap guard **only after a supplied end-of-input boundary** gives a different result: 1,004 reporting distinctions in four families. For instance, on four sites with five pulses of size two, LLLLR enters a neutral-exchange component while LRLLL is inert. Equal doses cannot explain that response. The boundary is real control cost, and its success does not rescue the always-on claim. Output awareness still requires knowing that the system has settled; there is no finite quiet-window guarantee here.

**Defeat:** selecting only locally harmless motions is not enough to create a continuously useful reporter without a fixed site or an episode-boundary signal. A local rule can preserve some historical differences while producing the wrong accessible summary. Run `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `82d4048b82142b07d37e68b30731bbd10527a0e3424879d4083500cdf3625ba1`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
