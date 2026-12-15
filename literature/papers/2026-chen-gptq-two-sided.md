# GPTQ-2D: Cubic-Time Two-Sided Adaptive Rounding

- Citation key: `chen2026gptq2d`.
- Jiale Chen; Torsten Hoefler; Dan Alistarh.
- arXiv:2607.27042v2, 5 November 2026; preprint.
- [Primary text](https://arxiv.org/html/2607.27042v2).
- Focused reading, 15 December 2026: Sections 3.1–3.2, 4.1–4.3,
  including Theorem 1's main-text proof; Section 4.4/Theorem 2 statement.
  Higher-dimensional appendix proofs, kernels and experiments not audited.

## Existing construction and transfer boundary

Two-sided quadratic rounding becomes a Kronecker-structured feedback problem.
An intermediate buffer reuses corrections, reducing square-layer feedback
work from quartic to cubic while preserving the exact-arithmetic rounding
trajectory. Alternative realizations expose different sequential depths.

This is a concrete prior for deriving cheaper implementations from a common
mathematical representation. Neither feedback reuse nor an anti-diagonal
schedule is new in itself. The application is prepared weight rounding;
its setup and per-entry feedback do not become a cheap online activation
observer merely by changing operands. Exact-arithmetic equivalence does not
establish bit-identical native execution. A live implementation must price
factor preparation, buffering, information deadlines, dependencies and finite
arithmetic. No reported GPU result was reproduced or transferred to target
accelerator time or energy.
