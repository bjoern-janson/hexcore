# Actual exclusive placement removes duplicate permits, not finite waiting risk

When both jobs are real, old snapshot permissions produce
164/512 histories above capacity. Atomic placement, an early
pin, and a timed pin with actual revalidation never overfill
the receiver. Timed reuse without revalidation permits 32
overfilled histories, since an expired holder still believes
it has access.

With one silently lost contender, actual atomic placement
serves the healthy job on time in 960/1,024 histories.
A preservice pin serves only 480, and a timed pin revalidating
real occupancy serves 768. These are contrasting schedules
with real cancellation and service order, not a proof of
bounded physical arbitration. The early pin is a resource
hold and can block before useful material is present, even
while it preserves exclusion.

See [classical context](REFERENCES.md). Run `bash run.sh`
in the archive for the sealed replay.
