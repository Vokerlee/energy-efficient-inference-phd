# NVIDIA Transformer Engine: GEMM speedups and quantization boundaries

- Citation key: `nvidia2026gemmboundaries`.
- Organization: NVIDIA; official documentation identifying version 2.21.0.
- Source: [GEMM Speedups Across Precisions](https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/speedups.html).
- Reviewed 14 December 2026: benchmark definitions and B300/H200 example descriptions. Benchmark code and results were not reproduced; the documentation is access-dated, not an immutable source artifact.

## Mechanism and comparison boundary

The documented benchmark distinguishes GEMM with per-step quantization from
GEMM whose operands are already quantized. Current and delayed scaling can
share the latter kernel despite different preparation costs. Matrix dimensions
also affect the comparison.

Use this as a strong baseline for distinguishing a native matrix primitive,
operand preparation and consumer-visible execution. Pre-quantized timing
does not establish the cost of producing or retaining that representation.
The examples concern transformer-layer GEMMs, not complete inference quality
or energy. Their GPU speedups do not price a different accelerator's ports,
observer, conversion pipeline or weight residency.
