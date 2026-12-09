# Sketching the Error, Not the Product: Post Hoc Fault Recovery for Half Precision GPU Matrix Multiplication

- Citation key: `napolean2026fpsketch`.
- Authors: Napolean, Pranav; Srivastava, Vikas; Periathambi, Napolean.
- Version: arXiv2609.19758v1,2026.
- Source: [primary text](https://arxiv.org/html/2609.19758v1).
- Reviewed:2026-12-01. Focused full-text reading,SectionsIII.C andVI.E; no reproduction.

Uses cached weight projections and post-product sketches to detect faults,
then conditionally localizes and recomputes entries. Floating-point sketch
noise depends on backend, operand format and accumulation order. Its clean
probe still performs a smaller product and reads operands/results; reported
cost can exceed the guarded GEMM. This is relevant prior art for inexpensive
projected checks, not a precision selector. Fixed-weight preprocessing does
not make online work free. Distinguish fault detection, real quantization
error estimation, controller-induced selection bias and hardware costs.
FP32 verification before output narrowing differs from checking stored BF16.

## Focused refresh — 2026-12-09

Primary Sections III.C–III.E describe a cached weight projection, a live
sketch-noise threshold and conditional entry recomputation. Do not describe the
whole method as offline calibration. Its residual identity targets algebraic
`AB`; validation uses a recomputed FP32 dot product with a rounding allowance.
That is not automatically a bit-exact custom-accumulator reference.

Detecting/localizing faults differs from accepting changed numeric outputs
because a specified quantizer's codes and metadata are preserved. Predetermined
margin refinement and simultaneous reuse guarantees are separate comparison
questions; their absence throughout the paper and novelty are not established
by this focused reading. Projection reads, cached-weight preparation and dirty
path work remain paid, including when a sketch is called a cheap probe.
