# Hawkeye: Reproducing GPU-Level Non-Determinism

- Citation key: `badash2026hawkeye`.
- Authors: Erez Badash; Dan Boneh; Ilan Komargodski; Megha Srivastava.
- Publication/version: accepted to MLSys2026; arXiv2603.20421v2,15May2026.
- Source: [pinned primary text](https://arxiv.org/html/2603.20421v2); [version metadata](https://arxiv.org/abs/2603.20421v2).
- Reviewed:2026-12-09. Status: **focused primary reading** of the problem definition, selected targeted-test descriptions and Section8. No implementation was built or reproduced.

## Mechanism and relevance

Characterizes Tensor Core multiplication, accumulation order, internal precision,
rounding and subnormal handling to reproduce hardware arithmetic on a CPU.
The authors cover Ampere, Hopper and Lovelace and several low-precision formats.
Their tests report bitwise agreement on100,000 random16x16 matrix products.
This is finite test evidence, not proof for every input or arbitrary library GEMM.

Useful as an exact-arithmetic comparator for accelerator research and numerical
simulation. Hardware-instruction fidelity must be distinguished from tolerance
to a changed result at model or program level.

## Open extensions and comparison limits

Section8 defers integration into complete model execution and an integer-based
GPU simulator. It reports CPU timings for4096x4096 products as a baseline.
These are author measurements, not our performance results or device latency.
The deferred GPU implementation is a research lead; a plain CUDA port alone
does not establish a novel method, especially given existing GPU emulators.

Compare fast simulator mechanisms with [Arbitor](2023-jiang-arbitor.md) and
instruction models with [MMA-Sim](2025-xie-mma-sim.md). Matching a primitive does
not automatically reproduce library tiling, K accumulation or adaptive decisions
through a full neural graph. Those need explicit execution contracts and tests.
