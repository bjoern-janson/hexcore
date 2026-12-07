# Study 2792: Old acknowledgement retires authority, not necessarily data

An asynchronous source finishes an old transaction. Its actual latch may retain the payload until another mandatory write, without another archive or continually reading it. A later branch can act on that payload only while it is genuinely present and only with separate live authority. A request to perform a literal new physical service also needs new stock.

Among 8,640 frozen contexts, protected use of the still-present ordinary latch completes 744 exactly with no extra bit and no hold. A real allowable hold reaches 840, using time before the next old write in the added 96. A paid snapshot or ordinary buffer reaches 2,160 with one extra cell and write. Blind unversioned read acts 2,160 times as well, but 708 are wrong, and another 708 use overwritten data that merely happens to agree, not a proof of preservation. Exact independent checks verify no old deadline miss is hidden.

The real distinction is custody versus contents: ending a transaction can remove authority without deleting the data immediately. Ordinary buffering and protected lifetime fully explain the gains. No value is obtained by keeping obsolete live authority active.
