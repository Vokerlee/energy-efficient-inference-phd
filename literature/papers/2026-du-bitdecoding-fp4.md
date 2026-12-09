# BitDecoding-FP4: Native FP4 KV Cache Decoding via Algorithm-System Co-Design

- Citation key: `du2026bitdecoding`.
- Authors: DaYou Du; Woon Yee Ng; Guangming Sheng; Nick Lau; Jianyi Cheng; Luo Mai.
- Version: arXiv2611.09825v1,6November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.09825v1).
- Reviewed: 2026-12-09. Focused primary reading of Sections3.1–3.3, Algorithm1 and AppendixC threshold calibration. System description inspected for scope; released kernel and results not reproduced.

## Mechanism and comparison boundary

Combines a two-term query representation, probability underflow handling
and key smoothing/rotation with block-scale search. Probability scales are
lifted through a common factor and a live choice between two scale maxima.
The switching threshold and key mean are calibrated beforehand. Runtime
decisions and prepared parameters coexist; neither wholly offline nor wholly
calibration-free describes the complete recipe.

Current key blocks also choose between two reconstruction-MSE candidates.
Native FP4 execution and stacked query computation are system mechanisms, not
proof of free additional products on another array. Fixed output width, query
batching, input traffic and cache metadata need separate accounting.

This is a strong comparator for underflow-aware scaling and combined
optimizations. Its inspected sections do not provide a deterministic local
output-budget controller for arbitrary supplied tensors. The evaluated domain
is KV decoding; transfer to compute-heavy video inference requires evidence.
No target-array FP4 primitive, timing or energy is assumed.
