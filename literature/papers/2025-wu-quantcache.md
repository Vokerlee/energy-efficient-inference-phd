# QuantCache: Adaptive Importance-Guided Quantization with Hierarchical Latent and Layer Caching for Video Generation

- Citation key: `wu2025quantcache`.
- Authors: Wu, Junyi and Li, Zhiteng and Hui, Zheng and Zhang, Yulun and Kong, Linghe and Yang, Xiaokang.
- Source: [primary text](https://arxiv.org/html/2503.06545v1).
- Reviewed:2026-12-01. Focused full-text reading,Section3.2 and implementation discussion; arXivv1 examined,ICCV2025 metadata verified.

## Contribution and comparison boundary

Combines denoising-step feature caching, content-dependent activation bit
allocation and structural redundancy handling. Weight sensitivity/balancing
includes prepared choices; activation thresholds respond to runtime metrics.
The inspected version uses empirical thresholds and describes CUDA kernels,
not a custom systolic implementation.

General joint caching/quantization and online bit allocation are therefore
established baselines. Its distance-versus-redundancy wording needs care:
Equation8 and surrounding explanations should not be copied as an unambiguous
hardware decision rule without checking metric direction, availability and
observer cost. It does not by itself establish the specific two-frame
source-format, banking or delayed-rounding contract.

Published venue:ICCV2025,pp.15035–15044. The examined method version is identified above.
