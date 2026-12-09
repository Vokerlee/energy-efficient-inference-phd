# Ecco: Improving Memory Bandwidth and Capacity for LLMs via Entropy-aware Cache Compression

- Citation key: `cheng2025ecco`.
- Authors: Feng Cheng; Cong Guo; Chiyue Wei; Junyao Zhang; Changchun Zhou; Edward Hanson; Jiaqi Zhang; Xiaoxiao Liu; Hai Li; Yiran Chen.
- Version: ISCA 2025; inspected arXiv:2505.06901v1.
- Source: [primary text](https://arxiv.org/html/2505.06901v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 3–4 and evaluation setup; hardware/results not reproduced.

## Mechanism and boundary

Integrates codecs into the GPU memory hierarchy. Activation blocks use live
uniform quantization, seven-bit signed codes and embedded scale/zero-point
metadata in a fixed 64-byte block. This differs from its weight/KV path with
prepared shared patterns and parallel Huffman decoding. Runtime encoding is
real; prepared patterns do not make all of Ecco offline.

Existing hardware already separates compressed storage from floating-point
computation and charges codec design. That broad combination is not novel.
The inspected activation path does not establish a quality-budget-driven
per-block width/retention policy for a spatial gated FFN. This coverage limit
alone does not establish novelty. Compare actual block alignment, decoder
placement, repeated consumption and calibration requirements; GPU L2/HBM
results cannot price another accelerator's on-chip general memory.
