# Fast Inner-Product Algorithms and Architectures for Deep Neural Network Accelerators

- Citation key: `pogue2024ffip`.
- Authors: Trevor E. Pogue; Nicola Nicolici.
- Publication: IEEE Transactions on Computers 73(2):495–509,2024; DOI:10.1109/TC.2023.3334140.
- Primary source: [full text, arXiv:2311.12224v1](https://arxiv.org/html/2311.12224v1).
- Reviewed: 2026-12-01. Focus: Sections III–V and result-metric scope in VI.

## Contribution and relevance

FFIP rearranges general inner products and systolic processing elements to
trade approximately half the multipliers for additions. It includes
data-dependent row corrections, prepared weight terms and pipeline/state
changes. Operand signs affect intermediate width growth. Its applicability
extends beyond convolution to dense linear and attention products.

Section V addresses memory controllers that initially limited core clock
frequency: partitioned memories and interleaving support slower local
controllers. This is a concrete comparator for feeding a faster multiplier,
not evidence that an algorithm creates extra read ports.

## Comparison boundary

The paper already implements fixed-point fast inner products in ML
hardware. Hardware absence cannot be claimed. FFIP changes the processing
element; it is not merely another GEMM schedule for an unchanged multiplier
or a photonic matrix interface. Extra additions, widths, corrections,
registers and memory must be compared alongside multiplier count. FPGA
throughput/resource efficiency is not a measured energy saving for our
architecture. Published results were not reproduced here.
