# ZipServ: Fast and Memory-Efficient LLM Inference with Hardware-Aware Lossless Compression

- Citation key: `fan2026zipserv`.
- Authors: Ruibo Fan; Xiangrui Yu; Xinglin Pan; Zeyu Li; Weile Luo; Qiang Wang; Wei Wang; Xiaowen Chu.
- Publication/version: ASPLOS 2026, Volume 2; DOI 10.1145/3779212.3790250.
- Source: [primary text](https://www.cse.ust.hk/~weiwa/papers/zipserv-asplos26.pdf).
- Reviewed: 2026-12-09. Focused primary reading: Sections 4.2–4.3, Algorithm 2 and its offline preparation description; artifact and performance not reproduced. Author publication page independently confirms metadata.

## Mechanism and comparison boundary

Prepared contiguous frequent exponent classes receive three-bit codes; exceptions retain complete BF16 values. Triple bitmaps and population counts locate common and exceptional values. A fused ZipGEMM decoder reconstructs weights directly in Tensor Core registers, avoiding a separate dense-weight materialization.

Fixed exponent windows, escape paths, hardware-compatible packing and fused load/decode/compute are existing mechanisms. The inspected implementation prepares a weight representation offline. An activation-window proposal must compare its current-cell preparation, supported queries, discarded tails, access pattern and observer requirements explicitly. Lossless storage also preserves raw BF16 consumers, which a query-only representation may not. Register/bitmap layouts and GPU timings cannot be copied to an unspecified SRAM bank layout or systolic interface. No kernel or performance result was reproduced.
