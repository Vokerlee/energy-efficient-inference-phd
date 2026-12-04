# Nearly Lossless Adaptive Bit Switching

- Citation key: `huang2025doublerounding`.
- Authors: Haiduo Huang; Zhenhua Liu; Tian Xia; Wenzhe Zhao; Pengju Ren.
- Version reviewed: arXiv:2502.01199v1, submitted 2025-02-03.
- Source: [primary full text](https://arxiv.org/html/2502.01199v1).
- Code: [authors' repository](https://github.com/haiduo/Double-Rounding).
- Reviewed: 2026-12-01; Section 3 and Appendix A.2; training not reproduced.

## Mechanism and comparison boundary

Double Rounding derives lower-width representations from a stored highest-width
integer weight model, using power-of-two-related weight scales. Multi-precision
joint QAT, precision-specific learning-rate control and Hessian-informed
sampling support the trained models.

Integer-to-integer bit switching and avoiding full-precision model storage are
already explicit goals here. “Nearly lossless” refers to the learned-model
results, not a universal bitwise identity with independently rounded arbitrary
BF16 activations. Compare initial quantization, learned scale/zero-point,
tie and clipping rules, activation versus weight storage, and hardware packing.
Neither its title nor accuracy results establish an untrained runtime source
controller or a particular im2col memory organization.

## Activation-specific clarification — 2026-12-04

Section3.1, Equations4–5, treats activations separately: their scale and zero
point can be learned independently for each width from the floating-point
activation. The shared power-of-two weight transition must not be attributed
to every activation path. Independent activation scales are therefore already
covered; the narrower comparison concerns preserving direct current-input
rounding after compact storage, without learning those scales or keeping the
original floating-point activation. This clarification uses the versioned primary
text above; no new implementation or quality result was reproduced.
