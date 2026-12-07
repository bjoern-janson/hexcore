# Study 3310 — A cheap static view can become expensive to maintain

Keeping the old cut coordinates and computing the new view on read avoids eager rewriting. But once old work genuinely uses the newly installed edge, that one operation changes the shared value and every affected old field. The lazy version stays logically correct only if those real writes are available.

You can do the full conversion once, or keep an actual separate initial anchor. The anchor preserves one-write native updates and serves both versions with extra read access, XOR and one retained bit. Under one setup and one update write, the stationary overlay fails all 32 matched new-edge events while the stocked anchor succeeds in all 32. The 3,432 literal traces and 32+32 controls independently replayed. See FIXTURES.md and sh replay.sh.
