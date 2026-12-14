# An SMT Formalization of Mixed-Precision Matrix Multiplication: Modeling Three Generations of Tensor Cores

- Citation key: `valpey2025smttensorcores`.
- Authors: Benjamin Valpey; Xinyi Li; Sreepathi Pai; Ganesh Gopalakrishnan.
- Source: [primary v1](https://arxiv.org/html/2502.15999v1); [artifact](https://github.com/pyxis-roc/tensor_core_semantics).
- Reading: §§4.2–5, 2026-12-09; solver and hardware experiments not reproduced.

## Mechanism and boundary

Uses parameterized bitvector semantics and SMT to generate tests distinguishing
arithmetic contracts. Alignment truncation differs from correctly rounded
toward-zero addition. Automatic test synthesis is established prior work.

The nine-term carry query times out; this is a solver result, not a proof of
impossibility or an open broad field. A constructive test must state its exact
model assumptions and observational alternatives. See also the later
[model refinement discussion](2025-khattak-tensor-core-models.md).

## Algorithm-comparison refresh, 2026-12-14

Section 6 uses a discriminating SMT query to show that the extra-work
Ootomo–Yokota method is not more accurate on every input than the Markidis
method. The authors explicitly preserve the distinction between this
counterexample and the earlier empirical average advantage. An ordering of
algorithmic effort is therefore not a universal pointwise accuracy ordering.
No solver or hardware result was reproduced here.
