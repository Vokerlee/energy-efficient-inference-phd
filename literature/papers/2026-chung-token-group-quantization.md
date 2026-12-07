# Hardware-Friendly Token-Group Activation Quantization for Low-Bit Mamba Super-Resolution

- Citation key: `chung2026tokengroup`.
- Authors: Jinwoo Chung; Jangho Kim.
- Source: [arXiv2610.16261v1](https://arxiv.org/html/2610.16261v1),12October2026.
- Reviewed: 2026-12-07; focused Sections5.1–5.4 and AppendixG. Not reproduced.

## Mechanism and boundary

Offline activation descriptors supply clustering labels; a trained two-layer
predictor selects fixed layer/site/group clipping bounds from current upstream
tokens. Bounds remain frozen; no live range estimation. AppendixG uses byte-aligned
buffers for four-bit codes. Its joint downstream oracle needs two block passes.

Distinguish prepared input-dependent routing from calibration-free observation.
The oracle's dependency cycle does not prove that streaming statistics for one
operand require replay. Charge predictor work, metadata and physical packing;
GPU acceleration does not establish systolic energy savings.
