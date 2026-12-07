# Study 3284 — A safe low-load operating mode may have no safe local entry

Compose Study 3282's literal driver selectors with Study 3283's exact slow-read timing semantics. Both fast and both weak views can be valid in a genuinely correlated current workload, yet a one-pin-at-a-time change must pass through unequal ages. Test whether weak read physically eliminates the old fanout conflict or merely moves the atomicity requirement to a mode change.
