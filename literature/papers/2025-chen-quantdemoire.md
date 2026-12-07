# QuantDemoire: Quantization with Outlier Aware for Image Demoiréing

- Citation key: `chen2025quantdemoire`.
- Authors: Zheng Chen; Kewei Zhang; Xiaoyang Liu; Kai Liu; Weihang Zhang; Mengfan Wang; Yifan Fu; Yulun Zhang.
- Source: [primary record](https://arxiv.org/abs/2510.04066v3).
- Reviewed2026-12-07: **current primary abstract and metadata; full method/evaluation pending**. No code/results reproduced.

## Mechanism, relevance and limits

The revised abstract describes sampling-based activation-range estimation, a small FP16 extreme-weight branch and frequency-aware calibration/fine-tuning for image demoiréing. Smooth-region representation and banding are distinguished from outlier errors. The paper reports a custom mixed-precision CUDA branch.

This is useful for lightweight observation and for task metrics that pooled tensor error can miss. Sampling placement, sample budget, range persistence and calibration requirements need full-method inspection; the abstract alone does not establish a cheap live hardware observer or applicability to arbitrary networks. Calibration/fine-tuning is an explicit part of the described framework. Its GPU acceleration does not establish matrix-array energy. Review the current revision rather than transferring claims from the earlier submission.
