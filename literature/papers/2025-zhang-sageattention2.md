# SageAttention2: Efficient Attention with Thorough Outlier Smoothing and Per-thread INT4 Quantization

- Citation key: `zhang2025sageattention2`.
- Authors: Jintao Zhang; Haofeng Huang; Pengle Zhang; Jia Wei; Jun Zhu; Jianfei Chen.
- Source/version: [arXiv:2411.10958v6](https://arxiv.org/html/2411.10958v6), 2025-06-08.
- Reviewed: 2026-12-04; **full-text focused reading**, Sections 2–3 and Tables 1–2.

## Mechanism and relevance

Uses live Q/K means and ranges, instruction-layout-aligned INT4 quantization,
FP8 probability/value operands, and separate FP32 accumulation between tile
products. Query smoothing includes a correction GEMV; it is not free arithmetic.
Per-thread groups follow GPU MMA ownership rather than a universal array layout.

The probability operand is an unnormalized exponential with values in [0,1].
The paper selects FP8 partly to retain small contributions that uniform INT8
can erase collectively. Narrow operands do not imply narrow score/output ports.
Optional value centering is another relevant correction baseline.

## Limits

Reported effective FP22 accumulation concerns tested Ada/Hopper FP8 MMA behavior,
not every FP32 operation or accelerator. Its GPU kernel/model results do not
establish systolic energy savings. Reduced precision plus online statistics,
smoothing and two-level accumulation are already combined here.

For centering identities, normalized probability rows sum to one; unnormalized
online-softmax tiles need their actual row masses. Do not copy a unit-row-mass
assumption into a tile-local correction. No implementation was reproduced here.

## Focused normalization revisit,13December2026

Section2.1 Equation1 defines an unnormalized exponential tile, a separate
row-sum recurrence and final division. AppendixA.3's unit-row-mass explanation
must be read at the final logical-probability level; it does not make each
tile or its cast weights sum toone. This is a notation/contract warning,
not an audited kernel bug. Centering and restoring a mean also changes which
approximation is computed when numerator and denominator weights differ.
