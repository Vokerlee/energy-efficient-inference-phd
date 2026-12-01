# WinoCNN: Kernel Sharing Winograd Systolic Array for Efficient Convolutional Neural Network Acceleration on FPGAs

- Citation key: `liu2021winocnn`.
- Authors: Xinheng Liu; Yao Chen; Cong Hao; Ashutosh Dhar; Deming Chen.
- Publication: ASAP 2021; arXiv:2107.04244v1.
- Primary sources: [metadata](https://arxiv.org/abs/2107.04244); [full text](https://arxiv.org/html/2107.04244v1).
- Reviewed: 2026-12-01. Focus: Sections III–IV, especially IV-C.

## Contribution and relevance

WinoCNN shares Winograd processing resources across kernel sizes with the
same transform extent. Its systolic mapping passes weights and tiles
between neighboring processing elements. A spatially folded BRAM bank
matrix supports parallel planar reads, with overlapping tiles reused by
the memory controller.

This directly informs the proposed im2col/Winograd feeder. Changing a
transform alone does not increase bank ports: the address mapping,
parallelism, reuse and buffering must jointly support the desired tile
rate. Spatial banking can trade channel concurrency for tile concurrency;
its published rates cannot be assigned to our bank geometry.

## Comparison boundary

Kernel-size resource sharing differs from sharing identical endpoint
weights between direct and temporal-F2 paths. Neither general sharing nor
a banked Winograd feeder is new. The inspected sections do not establish
our exact delayed-RNE source contract. A final novelty comparison must
include memory/control costs and the complete hardware design. No FPGA
results were reproduced here.
