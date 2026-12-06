# SGLang spatial Winograd Conv3D for video VAE decoding

- Citation key: `sglang2026vaewinograd`.
- Authors: SGLang contributors; software comparator, not a peer-reviewed paper.
- Version inspected: `58859cd81a40909faa7fdf85aa1ac00dbbb32d3b`, accessed2026-12-06.
- Primary sources: [implementation](https://github.com/sgl-project/sglang/blob/58859cd81a40909faa7fdf85aa1ac00dbbb32d3b/python/sglang/kernels/ops/diffusion/conv/winograd_conv3d_triton.py) and [CLI policy](https://github.com/sgl-project/sglang/blob/58859cd81a40909faa7fdf85aa1ac00dbbb32d3b/docs/docs/sglang-diffusion/api/cli.mdx).
- Reading status: entire360-line kernel module and focused CLI option; caller
  layer selection, quality benchmarks and GPU execution not reproduced.

## Implementation and relevance

Spatial F2/F4 transforms retain three temporal taps in the reduction dimension.
Input transforms compute in FP32, then store FP16 packed activations; transformed
filters are also FP16 and cached. F2 requests FP32 batched-GEMM output; F4 uses
FP16 output widened for the inverse. The entry accepts one channels-last BF16
volume. A special depth-six route reuses transformed frames; fused packing can
maintain two-frame causal history. Eligibility guards return to another path.

The CLI describes approximate decoding for eligible Wan2.2/Cosmos3 VAEs under
`high` quality, excluding `exact`/`lossless`. Automatic enablement is narrowly
hardware/workload gated; extra memory and first-decode cost are explicit.

This is a concrete modern generative comparator for transform placement,
intermediate storage, causal reuse and quality-gated fallback. The inspected
module does not implement producer-grid integer quantization, live source-header
precision certificates or a shared-SRAM systolic schedule. Its use of Winograd
for video VAE decoding prevents claiming that application alone as new. No speed,
quality, energy or deployment result is independently verified here.
