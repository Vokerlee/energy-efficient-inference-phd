# Automatic Verification of Floating-Point Accumulation Networks

- Citation key: `zhang2025fpannetworks`.
- Authors: David K. Zhang; Alex Aiken.
- Version: CAV2025, LNCS15933, pp.215–237; DOI10.1007/978-3-031-98682-6_12.
- Source: [primary source](https://theory.stanford.edu/~aiken/publications/papers/cav25.pdf).
- Reviewed: 2026-12-09; extended13December2026. Primary Introduction/Section2, plus arXivv1 Section4 Definition4, Section4.1 Proposition1 statement and opening Section5. Full transfer-lemma proofs and artifact not audited.
- Additional pinned primary: [arXivv1](https://arxiv.org/html/2505.18791v1).

## Mechanism and comparison boundary

Studies correctness of branch-free networks of rounded sums and TwoSum operations.
The proposed abstraction retains sign, exponent and leading/trailing zero/one
counts, reducing correctness questions to integer-linear satisfiability. An
unsatisfiable abstraction proves the property; satisfiability need not imply
a real counterexample. A new double-double adder is also presented.

The bit counts specify exact counts, rather than cumulative lower bounds.
This retains information near rounding boundaries that a numeric interval can
lose. Bit-structured abstraction is therefore an established comparator when
interval refinement becomes large. The inspected FPAN model uses sums and
TwoSum; coverage of multiplication-based controller scores is not established
by those sections alone.

An unsatisfiable abstract counterexample query proves the specified property;
a satisfiable query need not identify a concrete execution. Error bounds and
reproducing a particular recurrence remain different objectives. Full transfer
proofs, reported solver performance and code were not reproduced.
