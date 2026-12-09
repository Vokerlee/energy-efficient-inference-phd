# TensorRight: Automated Verification of Tensor Graph Rewrites

- Citation key: `arora2025tensorright`.
- Authors: Jai Arora; Sirui Lu; Devansh Jain; Tianfan Xu; Farzin Houshmand; Phitchaya Mangpo Phothilimthana; Mohsen Lesani; Praveen Narayanan; Karthik Srinivasa Murthy; Rastislav Bodik; Amit Sabne; Charith Mendis.
- Publication/version: PACMPL 9 (POPL), Article 29, 2025; DOI 10.1145/3704865; reviewed extended arXiv:2511.17838v1 (61 pages).
- Source: [primary text](https://arxiv.org/pdf/2511.17838v1).
- Reviewed: 2026-12-09. Focused primary reading: preconditions, reduction semantics, Section 8.1 and Section 10 limitations; proof artifacts not run.

## Mechanism and comparison boundary

Verifies tensor rewrites with symbolic shapes and unbounded rank, using
aggregated axes and bounded verification obligations. Reduction reasoning uses
uninterpreted reductions and symbolic-index relations to establish equivalence.
Conditional tensor rewrite verification is therefore an existing capability.

The inspected evaluation explicitly identifies difficulties with floating-point
precision reasoning and layout-sensitive operators. Algebraic rewrite validity
does not automatically certify a particular reduction order, quantizer or
hardware arithmetic. These limitations neither close every finite-arithmetic
case nor establish such a case as novel. A new search methodology needs an
actual useful transformation beyond generic verification infrastructure.
Evaluation and solver results were not reproduced.
