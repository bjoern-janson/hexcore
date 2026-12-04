# The act that empties a berth can change the next real deadline

With the berth adding no time, earliest current deadline
ties exact allocation in all tested three-, four- and five-job
settings, as expected from the usual fixed-window exchange.
With a two-tick one-place berth and five jobs it reaches
11,769/13,608, compared with 12,574 exact and 12,234 if
ties prefer the actually held job. Strict failures remain
without any tie.

One concrete cause: a job with the slightly later current
deadline occupies the berth. Serving it releases a real
place for a new job, whose own safe deadline is then different.
Serving the nominally more urgent job first can destroy that
later capability. A truthful current deadline is not a
description of which deadlines one's action will create.
This is a finite endogenous-window counterexample, not
a refutation of ordinary fixed-deadline scheduling.

See [classical context](REFERENCES.md). Run `bash run.sh`
in the archive to replay.
