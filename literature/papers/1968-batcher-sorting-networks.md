# Sorting networks and their applications

- Citation key: `batcher1968sorting`.
- Authors: Kenneth E. Batcher.
- Publication: AFIPS Spring Joint Computer Conference32,pp.307–314,1968.
- Source: [primary text](https://www.cs.kent.edu/~batcher/sort.pdf).
- Reviewed:2026-12-04; focused scope below.

## Mechanism and comparison boundary

Focused primary reading: comparison elements, odd-even merge construction, bitonic construction and sorting-memory discussion (author PDF, pp.307–311). Fixed comparison schedules provide bounded communication and parallel stages. The paper distinguishes odd-even merging from the more modular but larger bitonic alternative.

This is established infrastructure for ordering a small set of current activation statistics. It prevents presenting bounded sorting or a fixed compare/swap pipeline as a novel inference algorithm. Compare key width, stable row tags, payload movement, fanout, pipeline registers, buffering and clock constraints. A shorter key or fewer comparators alone does not establish lower circuit energy or sufficient end-to-end throughput. Historic serial-comparator timing must not be transferred to a contemporary accelerator. Our generated16-input odd-even reference has63 nodes/depth10, independently zero-one tested; it is a constructive control, not a minimum-circuit claim.
