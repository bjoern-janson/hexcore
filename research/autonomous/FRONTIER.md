# Research frontier

Generated from canonical publication records and [frontier intent](FRONTIER-INTENT.json).

- Latest study: [2766](experiments/2766-dijkstra-live-splice-predecessor/)
- Latest consolidation: [276](consolidations/276.md)
- Latest evidence SHA-256: `8b3a3237da12628f7c2345564995a0c265e9265bc5e01723a80a04000f9d852a`

Fresh predecessor state preserves live mutual exclusion through every atomic splice; an old sample, same-size fixed value and freshest successor do not. Useful shadow traffic only relocates writes.

**Next study 2767:** Find exactly when the atomic-change and fresh-copy requirement can be weakened: distinguish exclusive membership from a fresh value, and compare ordinary serialized protected handoff to using the next genuinely enabled old action as the structural splice opportunity.
