# HGA-Quant: Heterogeneity-Aware Quantization for AutoRegressive Visual Generation Models

- Citation key: `liu2026hgaquant`.
- Authors: Xinmeng Liu; Xianglong Yan; Kaicheng Yang; Weisheng Dong; Yulun Zhang.
- Source: [primary record](https://arxiv.org/abs/2610.15297v1).
- Reviewed2026-12-07: [primary method3.3 and Algorithm1](https://arxiv.org/html/2610.15297v1); no code/results reproduced.

## Mechanism, relevance and limits

T-BGR calibrates weight quantization with tail-weighted reconstruction. CAPS allocates activation precision using the known coarse-to-fine generation schedule and a linear-projection FLOPs proxy. Equations9–11 limit a FLOPs-weighted average-bit budget; a prefix-greedy rule assigns high precision to early stages until the next complete stage would exceed that budget.

At inference the plan is constructed once from the input scale schedule. Targeted linear modules switch precision at stage boundaries; prefill starts high. This is runtime stage switching, not an algorithm that observes current activation ranges/outliers to choose the stage plan. It should not be called non-dynamic altogether, nor conflated with a live value-dependent controller.

Stage/cost-aware mixed precision in modern image generation is established prior art. The reported FLOPs proxy and average bits do not characterize fixed-width matrix ports, source/correction traffic or energy. A cheaper live controller still needs a concrete hardware mechanism and end-task evidence beyond this distinction.
