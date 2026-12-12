# KLI-Quant: Task-Sensitive W4A4 Quantization for Diffusion Models via Decoupled Activation and Weight Error Control

- Citation key: `song2026kliquant`.
- Authors: Mo Song; Sen Dong; Ruiliang Zhou; Zhijie Yang; Yan Wang; Yuanzhe Li; Qinqin Chen; Jingyu Xin; Kang He; Chengru Song; Hayden Kwok-Hay So.
- Version: arXiv2611.40827v1,30November2026; preprint.
- Source: [primary paper](https://arxiv.org/html/2611.40827v1).
- Reviewed: 2026-12-12.

Focused primary reading: Sections3–4.3 and AppendixA.1–A.3; evaluation and kernels not reproduced.

## Mechanism and comparison boundary

Offline calibration combines activation-error second moments with frozen-reference downstream sensitivity to allocate a low-rank bypass, then optimizes residual weight scales/codes. The sensitivity surrogate linearizes the suffix, omits cross-token/layer interactions and averages token-dependent metrics. Small measured cross terms motivate dropping them; this is not an independence theorem or universal bound. A fused implementation shares the residual and rank-up accumulator.

This is close prior for propagation-aware diffusion quantization and combined optimization. Runtime activation conversion must be distinguished from prepared allocation and calibration. A lightweight live policy needs an explicit information/cost contribution; generic residual weighting or sensitivity-aware allocation is insufficient. Reported speedups do not establish another chip's energy, and the two-stage surrogate does not certify every network input.
