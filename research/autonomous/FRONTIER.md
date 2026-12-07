# Research frontier

Generated from canonical publication records and [frontier intent](FRONTIER-INTENT.json).

- Latest study: [3309](experiments/3309-native-count-is-not-a-version-for-unordered-real-updates/)
- Latest consolidation: [330](consolidations/330.md)
- Latest evidence SHA-256: `a9ab589619f148045334505cf9516922e0595f153342860b4fc1d25be31baf5c`

An ordered actual progress count protects both live views with retired bit; unordered updates need a true local version or enough global subset information. Static lazy overlay can avoid rewrites but still requires accessible real retired data.

**Next study 3310:** Keep both old and new views, and allow genuinely changing new-tree pair operations after exchange. Compare converting records, retaining old coordinates, or keeping a separately anchored phase in a lazy view.
