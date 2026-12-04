# Bitwise Systolic Array Architecture for Runtime-Reconfigurable Multi-precision Quantized Multiplication on Hardware Accelerators

- Citation key: `liu2026bitsys`.
- Authors: Yuhao Liu; Salim Ullah; Akash Kumar.
- Publication: reviewed arXiv:2602.23334v1, 2026-02-26.
- Source: [full text](https://arxiv.org/html/2602.23334v1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections III-A–C and IV-A.

## Mechanism and relevance

BitSys reconfigures bitwise multiplier masks for 1/2/4/8-bit modes and packs
multiple products into a fixed-width result. The accelerator reads layer
precision settings from a FIFO. Its multiplier channels are summed through
an input converter into one accumulator, rather than automatically providing
independent attention-head outputs. The activation stage includes requantization.

## Evidence and limits

Ultra96-V2 FPGA evaluation uses trained small MNIST networks. Runtime precision
configuration is real hardware support; it does not demonstrate autonomous
precision choice from live activation statistics. Multiplier channel packing
also does not establish a particular matrix-array output interface's capacity.
Compare accumulators, output routing, reconfiguration, bandwidth and model
quality before transferring claimed speedups to modern visual transformers.
