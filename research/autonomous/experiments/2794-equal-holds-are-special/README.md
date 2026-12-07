# Study 2794: Equal-duration holds are a special case

Three old-latch reads compete for the same real hold. Across 3,375 equal-length worlds, arbitration at actual latest activation ties exact optimum. Booking these same shortest intervals at earlier contact loses in 33 worlds. With unequal lengths, actual-start arbitration loses in 432 of 27,000 worlds, completing 28,458 reads versus the exact 28,890. Ordinary earliest finish matches the exhaustive optimum throughout.

A minimal strict-order failure within the registered windows is [0,4), [1,3), [3,5): the first long hold excludes both shorter holds, which fit sequentially. Every old reservation and read is accounted for. The equal-duration result follows because earliest start also means earliest finish; the exchange argument replaces the first chosen interval without losing later feasible work. It does not survive broader occupation duties and provides no novel scheduler.

Physical late binding removes premature storage occupancy only where a genuine shorter window is available. If changing which reader to support entails giving up a started hold, its actual rollback cost and previous service obligation become the next question.
