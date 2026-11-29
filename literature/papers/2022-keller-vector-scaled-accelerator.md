# A 17–95.6 TOPS/W Deep Learning Inference Accelerator with Per-Vector Scaled 4-bit Quantization for Transformers in 5nm

- Citation key: `keller2022vsqchip`.
- Authors: Keller, Ben; Venkatesan, Rangharajan; Dai, Steve; Tell, Stephen G.; Zimmer, Brian; Dally, William J.; Gray, C. Thomas; Khailany, Brucek.
- Publication: IEEE Symposium on VLSI Technology and Circuits, 2022.
- Source: [paper](https://d1qx31qr3h6wln.cloudfront.net/publications/C02-1.PDF).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: Two-page paper, especially Figures 2–7 and vector scaling, SRAM reuse and measurement conditions.
- Evidence: 5 nm inference-chip prototype and application evaluation.

## What it establishes

Implements per-vector scale handling with low-bit arithmetic and approximate nonlinear support, connecting numerical choices to a complete accelerator.

Sixteen vector lanes have independent 4-bit and 8-bit datapaths; each handles
64 or 32 elements respectively. Operand vector scales are 8-bit. The chip has
132 KB of input SRAM and 8.5KB of output storage. Its dataflow reads A once
per 16 cycles into registers, broadcasts each B read across 16 lanes, and
retains 24-bit partial sums locally. Address generators support convolution
as well as matrix multiplication. Quantization and temporal/spatial reuse
therefore belong to the same implemented baseline.

## Relevance to our goals

Silicon-level evidence that local scaling and its overhead belong in an inference hardware design.

## Limits and transfer conditions

Peak TOPS/W is not the energy benefit of activation adaptation alone. Quantization-aware fine-tuning and nonlinear approximations influence reported model quality.

The reported 0.8% VSQ efficiency penalty belongs to its stated operating
point and input density, not an arbitrary observer or group size. The design
also replaces GELU with ReLU and approximates softmax. A low-cost scaling
datapath does not establish the cost of an autonomous precision controller.
