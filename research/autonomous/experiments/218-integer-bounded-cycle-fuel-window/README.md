# The bounded valve needs a particular start, not a forever-clocked diet

The same fixed valve and one pooled capacity-four reservoir support arbitrarily many requests without unbounded material. It needs one first opportunity of exactly four total delivered-to-interface units. Then any second offer of at least four suffices, and every later request tolerates any finite total of at least two, with no upper bound and all packet sizes and operation interleavings. Internal retained material stays at or below 27 on these true paths and the quiet branch stays quiet. Reservoir overflow is discarded, and the previous recipient is replaced between settled requests. Repeated tasks and their physical boundary are supplied.

The boundary matters. Starting from the original history, allowing arbitrary surplus on the first request can still make the first receipt correct but the second impossible under this same valve, despite a large later offer. A witness uses an eight-unit first offer followed by four units. Allowing only a two- or three-unit minimum immediately after the exact start can still miss the second receipt. The eight-unit failure is not an invocation timeout; the exact reachable terminal state is archived. Once in the exact-four cycle, supplying at most one unit per request eventually starves it.

The proof enumerates a finite quotient: no physical pressure exceeds eight because the maximum powered update adds two only below or at six, and passive transfers cannot raise the maximum. All packet sizes above the quotient bound are represented by saturated stock and event-completion values; those counters exist in the verifier only. A complete cross-request graph establishes the infinite request guarantee within the declared environment rather than extrapolating observed short runs. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `5a1b068633d840a8614c0e7452f695bc968337cae0643e3b9f21f13fb199649a`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
