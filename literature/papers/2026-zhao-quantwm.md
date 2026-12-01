# QuantWM: Temporally Consistent 2-Bit KV Cache Quantization for Video World Models

- Citation key: `zhao2026quantwm`.
- Authors: Zhao, Jiaqi and Hu, Xiaobin and Yin, Bo and Jiang, Junpeng and Zhang, Miao and Yan, Shuicheng.
- Source: [primary text](https://arxiv.org/html/2609.26425v3).
- Reviewed:2026-12-01. Primary abstract/metadata only; full method and hardware-cost review pending.

## Contribution and comparison boundary

Reports that smaller key reconstruction error can still cause greater
attention-output degradation. It uses historical query sensitivity and
principal-subspace compensation to stabilize low-bit video KV caches.
This supports comparing receiving-operator effects rather than only local
MSE. Projection costs, calibration and exact online availability remain
unverified here. Attention-cache results do not establish a causal-convolution
algorithm or an energy benefit for a fixed array.
