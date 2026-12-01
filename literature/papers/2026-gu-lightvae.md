# LightVAE: Towards Compact and Efficient Video Autoencoders

- Citation key: `gu2026lightvae`.
- Authors: Gu, Shiqiao and Yong, Yang and Zhong, Fengjun and Gong, Ruihao and Lv, Chengtao and Fan, Xiangyu and Yang, Lei and Liu, Xianglong.
- Source: [primary text](https://arxiv.org/html/2610.14726v1).
- Reviewed:2026-12-01. Focused full-text reading,Sections4.1–4.3 and Appendix pointers; no reproduction.

## Contribution and comparison boundary

Preserves a dense aggregate spatial response while approximating temporal
correction with fixed low-rank weights. Folded execution shares current-input
convolution and caches projected history. Recovery uses a teacher suffix and
signed discrepancies to weight feature matching.

This is a strong comparator for temporal simplification, projected caches and
downstream-sensitive error treatment. Layer ranks and recovered weights are
prepared, rather than a live calibration-free source controller. Count enlarged
joint output channels, projection work and history storage; GPU speedups do not
establish systolic energy. The inspected method does not establish exact
future INT rounding from compressed source cells.
