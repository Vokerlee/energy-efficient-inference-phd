# Quantized Neural Network Inference with Precision Batching

- Citation key: `lam2020precisionbatching`.
- Authors: Maximilian Lam and Zachary Yedidia and Colby Banbury and Vijay Janapa Reddi.
- Version: arXiv:2003.00822v1, submitted 2020-02-26.
- Source: [primary full text](https://arxiv.org/html/2003.00822v1).
- Reviewed: 2026-12-02. Full-text focused reading of Sections 3.3–3.5 and 4.1–4.3. No implementation reproduced.

## Mechanism, evidence and comparison boundary

Decomposes weights and activations into packed bit planes and evaluates
products using AND/popcount operations. Accumulating selected planes exposes
a runtime precision knob and permits different activation and weight widths.
Weight rounding/clipping is prepared offline; activations are converted to
fixed point and rearranged during inference.

Despite the no-retraining/recalibration framing, Section 4.3 explicitly uses
exhaustive searches over layer weight/activation precision assignments.
A configurable number of bit planes therefore does not demonstrate autonomous
current-block precision selection. GPU benchmarks target batch-one,
memory-bound fully connected/recurrent workloads on NVIDIA T4; measured
kernel times include activation processing.

Useful as a strong configurable-precision comparator and a reminder that
activation/weight formats need not match. Its bit-serial software dataflow
is not automatically the throughput of a K128/K256 systolic engine.
Physical packing, partial sums, conversions and any autonomous controller
require separate accounting. GPU timing is not target-chip energy.
