# Evaluating Numerical Accuracy in Mixed-Precision Computing by Dual-Delta Testing

- Citation key: `xie2026dualdelta`.
- Author: Peichen Xie.
- Version: arXiv2602.10605v1,11February2026.
- Source: [primary manuscript](https://arxiv.org/html/2602.10605v1).
- Reviewed:13December2026. Focused Sections2–4 and the matrix-example setup/listings in5.1–5.2; experiments not reproduced.

## Mechanism and comparison boundary

Both implementations are evaluated on matched inputs against a higher-precision
oracle. The resulting two error samples support paired comparisons, distribution
summaries and diagnostics. This is relevant prior for comparing numerical
implementations, beyond merely comparing their outputs to each other.

The statistical interpretation needs care: failure to reject equal distributions
does not establish equivalence within a declared tolerance. A sign test concerns
sign probabilities, not an unrestricted mean difference; signed-rank inference
also needs its own assumptions. Higher precision or finite-precision MPFR does
not automatically make an oracle exact. Error variance alone does not establish
backward stability.

These are scope limitations of the inspected statistical claims, not reproduced
implementation defects. The method is a useful diagnostic baseline; it does not
itself supply a paid certificate preserving an adaptive controller's trajectory
or a policy ranking under a different numerical model.
