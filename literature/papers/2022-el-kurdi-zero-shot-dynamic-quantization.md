# Zero-Shot Dynamic Quantization for Transformer Inference

- Citation key: `elkurdi2022zeroshotdynamic`.
- Authors: Yousef El-kurdi; Jerry Quinn; Avi Sil.
- Publication: EMNLP2022 Industry Track; DOI10.18653/v1/2022.emnlp-industry.45.
- Sources: [metadata](https://aclanthology.org/2022.emnlp-industry.45/), [primary PDF](https://aclanthology.org/2022.emnlp-industry.45.pdf).
- Reviewed: 2026-12-07; focused Sections2–3.1. Not reproduced.

## Mechanism and comparison boundary

TM-IQR computes absolute maxima per token, sorts these maxima and clips the
activation tensor using the upper quartile plus1.5 interquartile ranges. This
is live, calibration-free clipping; weights are prepared at load time. The
reported implementation targets a C++ CPU inference engine and identifies the
second feed-forward projection as a sensitive location.

Use as an established robust-statistics comparator. Sorting token maxima,
retaining an activation cohort and applying a shared threshold still cost
latency/storage; the paper does not establish a one-vector-per-cycle hardware
observer or target systolic-array energy. A different cheap hardware observer
needs a concrete mechanism and comparison, not merely the term dynamic.
