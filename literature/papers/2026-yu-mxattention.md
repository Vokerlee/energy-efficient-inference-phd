# MXAttention: Data-Free Optimal Scaling and Pre-Normalization Quantization for MXFP4 Attention

- Citation key: `yu2026mxattention`.
- Authors: Jianlin Yu; Jing Lin; Linghui Kong; Aiyue Chen; Weiyi Sun; Chenyu Zeng; Wangli Lan; Jinxi Li; Zhuo Zheng; Ziyang Yue; Danning Ke; Fei Yi; Tianchi Hu; Yuan Ding; Yiwu Yao; Junsong Wang.
- Version: arXiv2607.24377v1,27July2026; preprint.
- Source: [primary text](https://arxiv.org/html/2607.24377v1).
- Reviewed: 2026-12-09. Focused primary reading of Sections4.1–4.2, equations21–39/Theorem1 and Section5.5 distinction between analytical and empirical optima. Complete appendix proofs and kernels not audited.

## Mechanism and comparison boundary

Derives a fixed7.25 scaling boundary for an integrated E2M1 projection-error
objective under a ceiling-based power-of-two scale family. The theorem uses an
absolutely continuous log-block-maximum law and the periodic density induced by
that family. Its distribution independence concerns this defined analytical
objective; it is not a statement that every observed tensor or downstream
operator has the same empirical-MSE optimum.

Pre-Normalization Quantization reuses the same quantized unnormalized weights
for numerator and denominator updates. This is an essential existing
normalization-consistency control. The mathematical identity still needs a
finite accumulator/division contract for a deployed kernel.

The method is data-free and evaluated on video diffusion, so neither calibration
nor memory-bound decoding defines all prior low-bit attention. It does not
automatically settle causal code selection or receiver-specific output budgets.
Generic normalization consistency and calibration-free scaling cannot be claimed
as new principles. Reported quality and performance were not reproduced; FP4
execution and energy are not assumed for the target array.
