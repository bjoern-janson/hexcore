# A fixed local occupancy threshold matches the offered local readout

In 144 predeclared configurations (24 history/layout/reload cases × six physical escrows), a selected fixed occupancy threshold and exact local buffer/sink counts both served 26 cases within three pulses, with identical minimum pulse budgets in all 26. Blind and sink-only feedback each served the same 20 at identical budgets; the threshold made six further cases feasible and shortened one already feasible case. Exact initial and subsequent augmented state served 28 and was sometimes faster. No arbitrary partition fallback was triggered.

For the previously defeated P4 five-step histories after one or two reloading pulses, a trapped buffer of capacity 3 or 4 could use threshold 1 or 2; reversible capacity 4 required threshold 3 among the tested monotone reads. This still supplies a choice of sensor design per case, a timed offer, adaptive pulse selection and stopping. It does not show a single universal threshold or a stationary controller. An irreversible sink flag alone cannot supply an early safe distinction in the additional cases.

`bash run.sh` checks the frozen protocol, runs the standard-library tests, and regenerates `results.json` with exact calibration and winning policy trees on the full schedule support. The pulse unit, threshold, initial loading and observation scope are declared in the protocol.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `99c25cd03c3ea5f9ab01fbcf4faeb040b21bb9ab41e89090c31ba03e22a1fa9c`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
