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
