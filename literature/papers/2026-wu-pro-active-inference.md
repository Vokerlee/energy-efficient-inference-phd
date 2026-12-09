# Pro-Active Inference

- Citation key: `wu2026proactive`.
- Authors: Skyler Wu; Yash Nair; Antoine Maechler; Emmanuel J. Candès.
- Version: arXiv:2610.34681v1, 26 October 2026.
- Source: [primary text](https://arxiv.org/html/2610.34681v1).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections 3.1–3.3, estimator (2), Theorem 1 and the finite-budget variance caveat. Proofs and experiments not reproduced.

## Mechanism and boundary

Selects labels without replacement from a finite pool while updating predictions
and acquisition probabilities from past observations. The estimator combines
observed labels, imputed remaining responses and an importance-weighted residual.
It is unbiased at finite sample sizes; its confidence intervals use a martingale
CLT and regularity conditions. Section 3.3 explicitly notes finite-budget
variance underestimation and possible undercoverage.

Adaptive finite-pool reference sampling is therefore a strong existing control.
Neither online predictor updates nor a simulator application alone establish
novelty. Correct state/label semantics, shared computation and reference costs
remain separate requirements, not capabilities shown absent by this review.
