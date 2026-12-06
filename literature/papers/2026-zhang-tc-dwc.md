# Accelerating dilated Winograd convolution with fused GPU kernel using tensor cores

- Citation key: `zhang2026tcdwc`.
- Authors: Shixiang Zhang; Jianguo Liang; You Fu; Rong Hua; Jianzhi Yu; Qianqian Li.
- Publication: Journal of King Saud University Computer and Information Sciences 38, article 225; 16 March 2026.
- Source: [full text](https://doi.org/10.1007/s44443-025-00452-1); [code](https://github.com/shibingzhang/TC-DWC).
- Reviewed: 2026-12-06. Status: **full-text focused reading**, §§4.2–4.4, 5.1–5.3, 6.1, 6.2.5.

## Mechanism and comparison boundary

Partitions dilated tiles by spatial residue, then reassembles outputs. Fused
TC-DWC retains transformed operands/results in shared memory, reuses layout
staging and reverses GEMM operand roles for tensor-core reuse. Fusion reduces
memory but loses some non-fused throughput: occupancy and layout costs matter.

FP16 transforms/operands and model-level checks are reported, without a live
precision controller. GPU speed is not target-array timing or energy. Its
large-activation footprint example omits small filter terms; our shared 2 MiB
argument arena must retain actual weight costs. Useful as a strong fused
baseline, not proof that materialization-free execution is universally best.
