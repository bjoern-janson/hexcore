# For two roles, one held tick removes the urgency selector

With one actual load per side and a shared serial actuator,
serve at arrival when only one is present. If both arrive
together, serve the unheld load first and the physically
held one next. A real left berth that adds one contact
tick makes this rule sufficient for every pair in the
stated two-arrival family, without reading either deadline.
The exact audit matches it on all 720 pairs. With no
additional held time, the rule reaches 624.

The rule fails under repeated work. One extra held tick
gives 424 of 448 three-job cases versus 439 for exact,
and 816 of 1,120 four-job cases versus 974. Even four
extra ticks can leave a true slot occupied while a new
load expires. Holding material and freeing a waiting
place are separate real capabilities. Run `bash run.sh`
in the archive to replay.
