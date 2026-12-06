# 2610 · Actual return, not a clean reset

Both authentic first service orders leave the **same paid terminal state**: old cargo genuinely delivered and consumed, C at its endpoint, B in bay slot 1, and directed contacts still oriented by the completed motions. No state was reinitialized. On this topology C can return 3→1→4→2 and B can then return 4→1, restoring actual contact directions and ordinary starter locations in four real moves. A new source payload enters on the B return. The second service can honor either authentic arrival order.

| Return control | Within 10 ticks | Within 11 ticks | Remaining condition |
|---|---:|---:|---|
| Slot/direction and physical load interlock | 4/8 | 8/8 | Maintained terminal slot, usable local direction and load interlock |
| Truthful event/load control | 4/8 | 8/8 | Same work authority; authorized event and load read |
| Ordinary exact planner | 4/8 | 8/8 | Same priced authority, knows actual contract |
| No load interlock | 4/8 existential | 8/8 existential | Earliest B movement breaks live support in all four loaded cases |
| Permanent B retirement or no fresh stock | 0/8 | 0/8 | Motion authority or consumed material missing |
| Pristine reset oracle | 4/8 | 4/8 | It erases the live holder and breaches the four loaded cases |

Position at bay and direction of the adjacent contact can stand in for the return event in this fixture. They cannot by themselves say whether the bay still bears old work. In the loaded cases the holder must wait one extra tick. Physical and conventional authority reach the same frontier; the oracle is neither physically reachable in zero time nor safe on the loaded cases. Old brace expiry is predeclared, work-conserving except when it must wait, and not a universal wall-clock guarantee. Architecture still uses the already supplied 2609 service, return links, source stock, return authority and physical interlock. This is a true two-episode composition on retained state, not growth of a new computation or a claim that any real reset hardware is free.

Run `./replay.sh`: 56 combinations, two authentic terminal traces and independent structural bound/replay. Follow the frozen preregistration in `C261-COMPARISON.md` before using the study in consolidation.
