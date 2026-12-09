# PTX sparse MMA storage, fragments and arithmetic contract

- Citation key: `nvidia2026sparsemma`.
- Author: NVIDIA.
- Version inspected: archived CUDA 11.2 / PTX ISA 7.2; access 2026-12-10.
- Source: [official manual](https://docs.nvidia.com/cuda/archive/11.2.0/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma-sp).
- Reading scope: Sections 9.7.13.4.7–8, 9.7.13.5.1–3; finite FP16/FP32 dense and sparse forms used by the experiments. Current full ISA coverage not claimed.

## Interface and boundary

Defines compressed 2:4 A values, retained-position metadata, dense B and warp
fragment layouts. Sparse K16 FP16 uses two A registers per thread, unlike dense
K16's four. Dense fragment register order and metadata-contributing lanes must
be checked before interpreting numerical differences.

The interface specifies a matrix operation, with arithmetic freedoms; it does
not promise bitwise equivalence with a differently shaped dense instruction.
PTX is translated to native code. These layouts justify fixture construction,
not an inference of physical circuit identity, device timing or energy.
