# The AetherFloat Family: Block-Scale-Free Quad-Radix Floating-Point Architectures for AI Accelerators

- Citation key: `morisaki2026aetherfloat`.
- Author: Keita Morisaki.
- Publication/version: arXiv2603.08741v1,2026-02-26; preprint.
- Source: [primary manuscript](https://arxiv.org/abs/2603.08741v1).
- Reviewed: 2026-12-02. **Full-text focused reading**, SectionVI(C), Figure2, SectionVII and stated limitations.

## Mechanism and relevance

Proposes custom base4 floating formats with explicit mantissas and block-scale-free inference. Its shared32-bit Galois LFSR distributes random bits across a SIMD group for training-gradient rounding. The paper explicitly uses deterministic inference/forward quantization; AF8 deployment requires quantization-aware fine-tuning.

Sharing a random source is therefore existing hardware prior art. The reported ablation compares sharing granularities; it does not supply an independent-lane probability certificate.

## Evidence boundary

Area/power claims come from Yosys/SkyWater130nm synthesis and OpenSTA with an assumed20% switching probability. They are not measured complete-accelerator energy. Reported QAT feasibility uses one model, one seed and200steps; system memory/pipeline effects remain unevaluated.

No hardware, QAT run or accuracy result was reproduced. Shared-RNG error correlations must be analyzed explicitly before adopting a confidence-bound controller. A changed numeric format is not a drop-in arbitrary-network integer-inference solution.
