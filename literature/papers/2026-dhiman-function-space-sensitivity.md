# Where Compression Hurts: Function-Space Sensitivity for Mixed-Precision Neural Network Quantization

- Citation key: `dhiman2026functionspace`.
- Author: Ravi Dhiman.
- Version: arXiv2612.03270v1,2December2026; author preprint.
- Source: [primary text](https://arxiv.org/html/2612.03270v1).
- Reading: focused Section3,5.6 and reported validity/scope boundaries,2026-12-08; unreproduced.

## Mechanism and comparison boundary

The method propagates each actual weight-quantization perturbation through
the logit Jacobian, retaining responses computed with JVPs. Calibration inputs
define additive sensitivities and directional interaction scores; exact
isolated-output controls separate vector preservation from linearization.

Interaction benefits depend on architecture, and stronger global ranking
does not guarantee better budget-constrained decisions. The paper explicitly
limits first-order validity and evaluates weights with full-precision activations.

This is relevant to error reinforcement/cancellation and numerical-validation
methodology. Generic directional error propagation is prior art. A JVP/profile
cache is not a lightweight live hardware observer; activation adaptation,
device energy and latency remain outside the reported scope. No result or
theorem from this work has been reproduced here.
