# Spatial routing trades one old-contact dependency for one physical bit

Across all 66 possible partial orders compatible with moving the old unit before it discharges, the no-record architecture has one minimal safe ordering: move, discharge, reset, then accept the new first bit. If movement already chooses a retained physical branch, the minimal constraints instead are “move before either discharge or reset” and “reset before the next write.” The old paid unit can discharge either before reset, after reset but before the new write, or after the new write itself. A separate captured eligibility bit gives exactly the same safe orders.

Thus one can remove waiting for the actual physical output on the new input path, but only by paying for route information before the destructive reset. Reset-before-route arguments create the same full modeled state from opposite old demands, and the same subsequent course necessarily gives a common outcome. Merely splitting into independent asynchronous stages without keeping that distinction is not equivalent.

Every successful partial order must work for all three possible old terminal contact states and both independent next first symbols, not just for the case where the old and new targets coincide. No path is scored by final recognition alone; the old unit is actually paid or absorbed. `bash run.sh`.

## Canonical reproducibility archive

[Download frozen evidence](evidence.zip). SHA-256 `becadd455737cac6785e73ae58eb60df736e2ab09cea9ff80a7744b6c8eccef7`. Extract and run the study's replay entry point described above or in publication.json. The clean publication replay passed. Archive is byte-identical to the originally sealed handoff.
