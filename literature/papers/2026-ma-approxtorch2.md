# ApproxTorch 2.0: A High Performance Simulation Framework of 8-bit Signed Integer Approximate Multipliers for Convolutional Neural Networks

- Citation key: `ma2026approxtorch2`.
- Authors: Ke Ma; Shinichi Nishizawa; Shinji Kimura.
- Source: [publisher full text](https://globals.ieice.org/en_transactions/fundamentals/10.1587/transfun.2025EAP1070/_f).
- Publication: IEICE Fundamentals E109-A(5),968–977,2026; publicized2025-11-21.
- Reading: full-text focused §§3.1–3.6,4.2–4.4,2026-12-07; unreproduced.

## Mechanism and comparison boundary

CUDA/LibTorch Conv2d/Linear emulate signed8 approximate products with a256KiB
result table. Tensor-range quantization precedes im2col; FP outputs preserve
framework compatibility. Retraining uses straight-through gradients.

Use as an existing fast arithmetic-emulation comparator. Reported speedups
concern simulation, not accelerator throughput or energy. Dynamic blockwise
precision, finite-bank service and propagation-aware acceptance remain separate.
Nonbilinear approximate products also require revalidating transformed
convolution identities; the paper's im2col choice does not prove that every
approximate Winograd design is impossible.
