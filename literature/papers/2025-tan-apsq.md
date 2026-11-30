# APSQ: Additive Partial Sum Quantization with Algorithm-Hardware Co-Design

- Citation key: `tan2025apsq`.
- Authors: Yonghao Tan; Pingcheng Dong; Yongkun Wu; Yu Liu; Xuejiao Liu; Peng Luo; Shih-Yang Liu; Xijie Huang; Dong Zhang; Luhong Liang; Kwang-Ting Cheng.
- Publication: arXiv:2505.03748v1, 2025-04-10.
- Source: [paper](https://arxiv.org/abs/2505.03748v1); [reviewed full text](https://arxiv.org/html/2505.03748v1).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§II-A, II-B, III-A–C and IV-A–C.

## Mechanism and relevance

APSQ requantizes a new partial sum together with the preceding reconstructed
accumulation state. Learned power-of-two scales replace rescaling multipliers
with shifts. Grouping combines separately quantized partials with less frequent
recurrent updates, reducing repeated rounding. Four buffer banks, shifters,
adders and a controller support different group configurations.

Scales are prepared through QAT with a teacher. The changing control encoding
selects update operations; it is not an autonomous runtime range estimator.
Accuracy does not improve monotonically with group size.

## Comparison boundary

Grouped compressed accumulation is established. Energy estimates depend on
stationary dataflow, tile sizes and whether partials spill beyond local buffers.
The preliminary analysis and experimental section use different buffer sizes;
retain the configuration associated with each result. A reported partial-sum
energy fraction is not a universal accelerator ratio. Neither modeled savings
nor trained accuracy transfers directly to calibration-free generative inference.
