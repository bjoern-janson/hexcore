# Study 3306 — A tree can maintain all future cut parities locally

Store one side's parity for every real tree edge. An actual old operation that flips the ends of one tree edge changes only that edge's retained bit. The system does not need to predict which cut will later matter or update all records. This uses one independently retained bit per edge plus genuinely known total parity.

Add a real chord and the property changes: its flip changes every cut on the original tree path, up to five writes in the six-site freeze. The raw-state alternative has simpler writes but can need several true reads for a later cut. This is a concrete routing/representation trade, not free memory or computation. Independent literal edge removal and phase replay cover all 1,441 trees. See FIXTURES.md and sh replay.sh.
