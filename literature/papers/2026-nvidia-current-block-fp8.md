# NVIDIA Transformer Engine: current, blockwise and MXFP8 scaling

- Citation key: `nvidia2026currentblockfp8`.
- Organization: NVIDIA.
- Type: official implementation documentation; pages identify version2.21.0.
- Sources: [current scaling](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/fp8_current_scaling/fp8_current_scaling.html), [blockwise scaling](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/fp8_blockwise_scaling/fp8_blockwise_scaling.html), [MXFP8](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/mxfp8/mxfp8.html).
- Reviewed: 2026-12-03. Status: **focused official documentation reading**.
- Reading focus: current maximum, rounding, scale granularity, transpose semantics and implementation boundaries. Recipes were not executed.

## Established comparison baselines

Current scaling obtains a tensor maximum, scales to the FP8 range and applies
nearest-even conversion. Its documented standalone implementation reads the
tensor twice. This is not a universal lower bound for a fused producer or a
small buffered statistics group.

Blockwise scaling defaults to E4M3, activation groups of128 consecutive values
and weight tiles of128×128. Scale containers are FP32, normally constrained to
powers of two. Documented Hopper execution emulates block-scaled products in
software; Blackwell requires binary scales. More granular scales therefore
already exist independently of a new runtime precision selector.

MXFP8 uses one E8M0 scale per32 consecutive values. It derives that scale from
the current group's maximum; no history is needed. Rowwise and columnwise
quantizations generally differ and must originate independently from the
high-precision values. Native support and storage-layout details are specific
to the documented GPU architecture.

## Relevance and limits

An integer controller needs stronger comparisons than uniform BF16: scaled
FP8 already reduces operand codes to eight bits using live statistics. Compare
weight-only and activation changes separately, with matched receiving arithmetic.
Also compare scale/header and postprocessing costs for finer groups. These
documentation pages describe recipes and training examples, not an autonomous
inference-quality policy or a numerical guarantee for another device.

A K256 physical dot product can contain several smaller scale groups. It then
needs scale reconciliation or independently scaled partial sums; finer source
groups do not automatically inherit a single-scale K256 instruction's cost.
Conversely, using K256 groups in a prototype is not a faithful implementation
of the documented128-value blockwise or32-value MXFP8 recipes.
