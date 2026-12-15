# NVIDIA PTX ISA 8.7: stochastic packed conversion

- Citation key: `nvidia2025ptxstochastic`.
- Organization: NVIDIA; CUDA 12.8.0 archived PTX ISA 8.7 documentation.
- Sources: [conversion instruction](https://docs.nvidia.com/cuda/archive/12.8.0/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cvt), [Figure 40](https://docs.nvidia.com/cuda/archive/12.8.0/parallel-thread-execution/_images/cvt-rs-rbits-layout-f8-f6.png).
- Reviewed: 2026-12-15. **Focused primary reading:** `cvt` syntax, random-operand allocation, `.rs` carry rule, saturation, version/target notes; Figure 40 viewed directly. No compilation or hardware test.

## Relevant contract and limits

Packed stochastic conversion takes a supplied `.b32` random operand. For FP8/FP6, each halfword serves two values. Rounding uses a carry involving discarded significand bits. The instruction does not itself specify the caller's seed distribution or conditional independence from live data.

The figure's halfword allocation alone is insufficient to infer identical thresholds within a pair. A software or device-specific bit mapping needs separate evidence. This documentation supplies neither an inference precision controller nor an energy measurement.
