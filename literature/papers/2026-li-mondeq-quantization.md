# Quantization Robustness of Monotone Operator Equilibrium Networks

- Citation key: `li2026mondeqquantization`.
- Authors: James Li; Philip H. W. Leong; Thomas Chaffey.
- Version: arXiv2603.10562v1, 11 March 2026.
- Source: [primary text](https://arxiv.org/html/2603.10562v1).
- Reading: Sections II–IV-B, including Corollary 2, 2026-12-12; backward analysis and MNIST experiments not reproduced.

## Mechanism and comparison boundary

Bounds weight perturbation relative to a strong-monotonicity margin and relates
it to equilibrium displacement. Solver step conditions must use the perturbed
constants; preserving a positive margin does not validate any unchanged step.

The analysis also includes activation rounding and arithmetic error at each
iteration. Bounded defects yield a neighborhood of the shifted equilibrium;
summable defects yield convergence. Increasing quantizer precision to make
defects decay is explicitly discussed. Thus this is not a weight-only analysis,
and adaptive precision for convergence is already prior.

Separate weight-induced target displacement, iteration error and downstream
task quality. A bounded neighborhood permits finite-precision cycles. The
inspected sections do not supply a paid observation interface or a complete
hardware controller. Those limitations do not establish novelty by themselves.
