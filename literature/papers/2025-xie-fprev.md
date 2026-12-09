# Revealing Floating-Point Accumulation Orders in Software/Hardware Implementations

- Citation key: `xie2025fprev`.
- Authors: Peichen Xie; Yanjie Gao; Yang Wang; Jilong Xue.
- Version: USENIX ATC 2025, pp. 1425–1440.
- Sources: [proceedings record](https://www.usenix.org/conference/atc25/presentation/xie); [primary PDF](https://www.usenix.org/system/files/atc25-xie.pdf).
- Reviewed: 2026-12-09; focused primary Sections 3.2, 4 and 5, including Algorithms 2–4. Software not reproduced.

## Mechanism and assumptions

FPRev uses deliberately large cancelling values to mask selected summands.
Outputs reveal subtree sizes, from which it reconstructs the accumulation
tree. The extended algorithm handles multiway trees for fused summation.
Automatic accumulation-order discovery is therefore an existing capability.

Section 3.2 explicitly fixes the order for an implementation, hardware and
input length. Randomized implementations and orders depending on summand
values are excluded. This is a declared scope boundary, not a defect in the
stated problem.

## Relevance and comparison scope

Provides a concrete baseline for numerical probes and arithmetic reconstruction.
A stateful range controller requires experiments that distinguish histories;
a single fixed tree does not describe that object. This distinction alone
establishes neither a useful algorithm nor novelty: compare active system
identification and conformance testing before proposing such a contribution.
