# 1046: Is a bounded live FIFO enough, or does constructive progress need true net drainage?

Use actual atomic check-dequeue, finite queue capacity, and
one real moving defect. The producer may append new actual
records before each consumer operation only where space
exists, with a stated physical inter-arrival spacing or
burst reserve. Test zero, periodic, and unrestricted
per-slot ingress at matched capacity. Test defect relocation
into any genuinely outstanding record versus a scoped foil
where ingress cannot inherit the defect. Also compare
preserved immutable admissions with current live recovery:
stopping a real writer changes physical arrival dynamics,
not a new observation. Measure actual operations and give
an order-sensitive constructive drain criterion.
