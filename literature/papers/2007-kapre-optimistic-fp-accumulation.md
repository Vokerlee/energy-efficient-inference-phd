# Optimistic Parallelization of Floating-Point Accumulation

- Citation key: `kapre2007optimistic`.
- Authors: Nachiket Kapre; André DeHon.
- Version: ARITH18, 2007, pp.205–216; DOI10.1109/ARITH.2007.25.
- Source: [primary text](https://nachiket.github.io/publications/fp-accum_arith-2007.pdf).
- Reviewed: 2026-12-09. Primary SectionsII-C and III-A–D, including Figure4; FPGA evaluation not reproduced.

## Mechanism and comparison boundary

Targets the specified sequential floating-point sum. A parallel prefix
provides a candidate trajectory; independent adjacent-prefix checks test its
recurrence. Failed candidates undergo iterative error-prefix correction.
Convergence can require sequentially many iterations.

Exact ordered accumulation and speculative prefix validation are therefore
established mechanisms. The inspected algorithm uses floating-point correction;
this reading does not establish whether compressed fixed-spacing transition
representations are covered by other work. Distinguish this reference from
rounding the exact real sum once. No implementation was reproduced.
