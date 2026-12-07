# SignRot: LLM Quantization with Massive Outlier-Aware Sign-Adjusted Rotation

- Citation key: `gim2026signrot`.
- Authors: Jaehun Gim; Jaewoo Kim; Gyuwan Kim; Seo Yeon Park.
- Source: [primary record](https://arxiv.org/abs/2611.16502v1).
- Reviewed2026-12-07: **current primary abstract and metadata; full method/evaluation pending**. No code/results reproduced.

## Mechanism, relevance and limits

The abstract describes a sign adjustment of a Hadamard rotation to avoid splitting a massive outlier into a bimodal distribution. Asymmetric activation quantization absorbs the resulting mean shift. The method uses one calibration forward pass and adds elementwise sign changes to the existing online rotation rather than a new dense product.

This is a comparator for bias/outlier handling and cheap online representation changes. It does not establish a calibration-free source controller: prepared channel information remains part of its setup. Rotation, zero-point correction, storage and hardware service must still be priced. The abstract does not resolve a bounded sparse refinement format, source-buffer lifetime or Winograd array energy. Full derivations and implementation remain to be read.
