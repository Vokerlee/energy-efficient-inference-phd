# Model-Preserving Adaptive Rounding

- Citation key: `tseng2026yaqa`.
- Authors: Albert Tseng; Zhaofeng Sun; Christopher De Sa.
- Publication: ICML2026, PMLR306:122351–122370; arXiv:2505.22988v3.
- Sources: [proceedings](https://proceedings.mlr.press/v306/tseng26b.html); [full text](https://arxiv.org/html/2505.22988v3).
- Reviewed:2026-12-01. Scope: Sections2–3.2, especially Eq.2 and Theorem3.4.

## Contribution and comparison

YAQA performs offline weight rounding with input/output Kronecker-factored
Hessian sketches. Its objective includes downstream model behavior rather
than only immediate layer reconstruction. Feedback and sketch construction
require preparation; the resulting quantizer adds no inference-time
rounding optimizer.

This is relevant to output-sensitive error analysis and any proposed
offline software hints. Downstream sensitivity and two-sided rounding
feedback are established directions, not novelty by themselves. YAQA does
not provide the live activation-range controller or encoded-source reader
tested here.

## Mathematical scope

Theorem3.4 bounds a Hessian quadratic form. Equation2 introduces that form
as a local approximation to model KL divergence. Its bound must not be
presented as an unconditional guarantee on exact finite-perturbation model
quality. This distinction also applies when reusing local propagation
models for hardware precision decisions. No published results were
reproduced in this review.
