# Automatic Verification of Floating-Point Accumulation Networks

- Citation key: `zhang2025fpannetworks`.
- Authors: David K. Zhang; Alex Aiken.
- Version: CAV2025, LNCS15933, pp.215–237; DOI10.1007/978-3-031-98682-6_12.
- Source: [primary source](https://theory.stanford.edu/~aiken/publications/papers/cav25.pdf).
- Reviewed: 2026-12-09. Primary Introduction and Section2 definitions; subsequent abstraction proofs and artifact not audited.

## Mechanism and comparison boundary

Studies correctness of branch-free networks of rounded sums and TwoSum operations.
The proposed abstraction retains sign, exponent and leading/trailing zero/one
counts, reducing correctness questions to integer-linear satisfiability. An
unsatisfiable abstraction proves the property; satisfiability need not imply
a real counterexample. A new double-double adder is also presented.

This supports abstraction-based arithmetic reasoning as an established approach.
It does not, from these inspected sections alone, establish coverage of every
exact ordered-accumulation acceleration method. Error bounds for a network and
computing a particular sequential recurrence are different objectives. Full
soundness proofs, later algorithms and reported solver performance were not
reproduced.
