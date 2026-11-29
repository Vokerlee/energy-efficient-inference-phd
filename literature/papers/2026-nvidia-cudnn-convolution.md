# cuDNN convolution algorithms and architecture-specific support

- Citation key: `nvidia2026cudnnconvolution`.
- Author: NVIDIA.
- Publication: cuDNN Backend documentation, version 9.22.0; companion convolution performance guide.
- Sources: [algorithm enumeration](https://docs.nvidia.com/deeplearning/cudnn/backend/v9.22.0/api/cudnn-ops-library.html#cudnnconvolutionfwdalgo-t), [performance guide](https://docs.nvidia.com/deeplearning/performance/dl-performance-convolutional/index.html).
- Reviewed: **2026-11-30**. Status: **focused official-documentation reading**, forward algorithm descriptions and performance-guide Sections 3–4; no runtime benchmarking.

## What the sources establish

The performance guide distinguishes implicit-GEMM and transform algorithms.
Implicit GEMM forms convolution operand tiles during loading, without storing
a complete im2col matrix. Winograd and FFT change the arithmetic representation.
The guide recommends algorithm selection for actual convolution parameters;
it is not a current benchmark establishing a universally fastest algorithm.

Version 9.22.0 explicitly marks the legacy forward algorithm
`CUDNN_CONVOLUTION_FWD_ALGO_WINOGRAD` unsupported on Hopper and later GPU
architectures. `WINOGRAD_NONFUSED` is described separately. Do not extend the
specific restriction into an unsupported claim that every Winograd variant,
custom implementation or graph engine is unavailable on those devices.

## Relevance and limits

A credible baseline is optimized implicit lowering, not necessarily a fully
materialized im2col tensor. Compare format, shape, fusion, workspace and target
architecture before ranking it against Winograd. API support establishes
availability restrictions, not measured superiority on our systolic array or
photonic backend. NVDLA's explicit Winograd hardware is a separate architecture.
