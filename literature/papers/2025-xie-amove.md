# Amove: Accelerating LLMs through Mitigating Outliers and Salient Points via Fine-Grained Grouped Vectorized Data Type

- Citation key: `xie2025amove`.
- Authors: Xilong Xie; Liang Wang; Limin Xiao; Meng Han; Lei Liu; Xiangrong Xu; Jinquan Wang; Zhen Song; Xiaojian Liao.
- MICRO2025,854–868; DOI10.1145/3725843.3756113.
- Source: [publisher](https://doi.org/10.1145/3725843.3756113).
- Reviewed2026-12-07: publisher-indexed Sections4.1–4.3/5.2/5.4/5.6; direct full-text open failed. No implementation reproduced.

## Mechanism and comparison boundary

Uses a shared base scale/residual plus cluster encodings. Activations support
online residual estimation from cluster/base-scale deviations, alongside
offline calibration. Thus compact live scale metadata is already prior work.

Systolic/tensor-core proposals include scale decoders, coupled dequantization
and a customized instruction. Compare cluster-scale retirement and buffer
bandwidth against fixed-K256/N128 execution. Different workload names alone
do not establish novelty. The indexed method does not establish our particular
degree-bounded HIGH/offset admission or its physical energy; neither is an
automatic advantage. Full artifact, implementation and evaluation audit remain
pending.
