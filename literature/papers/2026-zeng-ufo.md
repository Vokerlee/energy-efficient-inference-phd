# UFO: Unlocking Ultra-Efficient Quantized Private Inference with Protocol and Algorithm Co-Optimization

- Citation key: `zeng2026ufo`.
- Authors: Wenxuan Zeng; Chao Yang; Tianshi Xu; Bo Zhang; Changrui Ren; Jin Dong; Meng Li.
- Version: arXiv:2602.18758v1, submitted 2026-02-21; preprint.
- Source: [primary full text](https://arxiv.org/html/2602.18758v1).
- Reviewed: 2026-12-01. Status: **full-text focused reading**.
- Focus: Sections IV-A and V, Lemma 1 and Algorithms 1–2; protocol/code not reproduced.

## Mechanism

Jointly reduces multiplication count and communication in secure two-party
inference. Quantized Winograd uses bit extensions before transforms and
accumulation. Lemma 1 bounds extra bits using transformation-column L1 norms;
F2 limits extension overhead. Hessian-based layer weight precision allocation
and QAT address accuracy. Prepared bit re-weighting accommodates transformed
weight outliers; inference uses the resulting bit-serial OT representation.

## Comparison boundary

Already combines low precision, transform headroom, outlier handling and a
cost constraint. Its layer allocation/finetuning differs from untrained
current-block hardware path selection. Bit re-weighting benefits a secure
bit-serial protocol and does not directly implement ordinary fixed-width
integer systolic multiplication. Protocol communication is not on-chip SRAM
traffic or device energy. Use its explicit transform-growth/cost treatment
as prior art, without transferring its performance claims to another backend.
