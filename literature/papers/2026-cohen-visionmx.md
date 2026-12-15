# VisionMX: Unlocking Microscaling Post-Training Quantization for Vision Models

- Citation key: `cohen2026visionmx`.
- Authors: Elad Dror Cohen; Ofir Gordon; Lior Dikstein; Idan Achituve; Hai Victor Habi.
- Source: [primary record](https://arxiv.org/abs/2610.03218v1).
- Reviewed2026-12-07: [primary method5.1 and analysis4.3](https://arxiv.org/html/2610.03218v1); no implementation/results reproduced.

## Mechanism, relevance and limits

VisionMX distinguishes block-scale error, weight/codebook alignment and nonnegative activation underuse of signed codes. Its activation affine correction shifts/scales channels before dynamic MX quantization. Equation5 and the following objective choose those channel parameters from calibration activations, shared across samples and spatial positions. Dynamic block scales therefore coexist with prepared affine parameters; these are different decisions.

RangeRound optimizes bounded weight-rounding candidates on a nonuniform grid. The paper evaluates classification and additional vision tasks. Neither affine recentering nor combining it with dynamic block scales is a new contribution by itself.

This is a strong preparation-dependent baseline for range asymmetry. Compare it with current-row affine parameters and explicitly pay inverse corrections, padding and source retention. Foldability in the paper does not establish a free correction for arbitrary runtime row-varying shifts. Exact convolution-boundary treatment, deployment kernels and physical energy remain unverified here; no matrix-array benefit is inferred from code occupancy alone.

## Refreshed rounding proof comparison

Reviewed15December2026: primary Theorem4.1 and AppendixC.1--C.2 proofs,
including CorollaryC.1. A factor-two positive-definite Hessian condition
places the unique uniform-INT4 optimum among adjacent up/down assignments.
The proof moves a maximum-error coordinate toward its reference value.
For nonuniform grids, a maximum-gap bound supplies a sufficient candidate
window. The scaled version checks the transformed Hessian; unequal scales
do not preserve its dominance condition automatically.

These are established quadratic candidate-set guarantees. They differ from
comparing prescribed fine and coarse quantizers for every finite source,
but that distinction alone establishes no new theorem's priority. The task
quadratic approximation, its remainder and physical execution remain separate
obligations. No new implementation or experiment was reproduced.
