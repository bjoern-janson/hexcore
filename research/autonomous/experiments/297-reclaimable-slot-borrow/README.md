# A reserved slot can do useful temporary work if it is physically reclaimable

Across 120 matched timing configurations, keeping the reservation idle serves every primary but no borrower. A conservative fit check using the earliest possible arrival, not a forecast of the actual one, serves both in 40. An honest one-tick warning plus real one-tick withdrawal serves both in 66 and never misses the primary, though it discards 40 units of partial secondary work across the 120 cases. An instant-preemption upper shares that success at this warning horizon. With two withdrawal ticks and only one of warning, the same borrower policy misses primary arrival in 24 cases. Lose the warning altogether and a nonzero withdrawal cannot protect every case. Simply treating actual “requested abort” as “empty slot” would conceal those failures.

In the frozen model the safe bound is physical withdrawal delay no greater than reliable lead time. A late alarm can still succeed when there was no overlapping borrower or when it genuinely completes in time; there is no universal outcome from nominal reversibility alone. A timing-safe fit arm avoids wasted prework by requiring own duration to complete before the earliest possible primary, but leaves potential later slack unused. Advance signal or constructive capacity is not forecasting.

The archive enumerates true arrivals, both independent completion credits, retained slot duration, paid withdrawal and lost actual work. Run `bash run.sh`, then `sha256sum -c MANIFEST.sha256`. Standard-library Python only; this concerns an abstract reservation, not live service operations.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `5c2c6904d9cd9049440ec0c229cca33228a31ffedf87ff9538184560c28fcf30`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
