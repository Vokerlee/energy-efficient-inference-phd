# How to keep pushing ML accelerator performance? Know your rooflines!

- Citation key: `verhelst2025rooflines`.
- Authors: Marian Verhelst, Luca Benini and Naveen Verma.
- Version: arXiv2505.16346v2, 23 May 2025; preprint.
- Sources: [version record](https://arxiv.org/abs/2505.16346v2), [primary text](https://arxiv.org/html/2505.16346v2).
- Reviewed 14 December 2026: Sections II.A–B, III.B–D and IV.B. Initial reading used v1; the focused passages were checked in v2. Implementations and physical measurements were not reproduced.

## Existing apparatus and comparison boundary

The framework separates throughput ceilings from additive energy accounting
across memory levels. It relates quantization, sparsity, reuse and utilization;
this general unification is already prior. Fewer executed operations can move
a workload toward a bandwidth limit without eliminating its energy benefit.

Use the framework when a transformation changes the amount of arithmetic
itself: useful work, issued work and transferred bytes need separate ledgers.
Its technology examples do not price our on-chip buffers or matrix interface.
Finite operand legality, current-statistic acquisition, prepared-state versions
and decoder service require their own contracts. A compute-limited throughput
label alone does not identify the largest energy component.
