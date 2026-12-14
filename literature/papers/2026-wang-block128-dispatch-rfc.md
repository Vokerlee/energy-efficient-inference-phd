# Block128 FP8 expert-parallel dispatch: late scale ownership

- Citation key: `wang2026block128dispatch`.
- Author: GitHub contributor `new-TonyWang`.
- Type: open Megatron-LM RFC, issue 8675, opened 2026-10-29; last updated 2026-11-30 at review.
- Primary: [RFC and technical description](https://github.com/NVIDIA/Megatron-LM/issues/8675).
- Reviewed: 2026-12-14, strategies 1–2, requantization details, scheduling invariants and validation claims. Linked implementation was not independently audited or executed; this is not an accepted paper or verified release feature.

## Mechanism and comparison boundary

Destination columnwise scales depend on tokens from several ranks. The RFC
compares rowwise-only FP8 transport followed by receiver requantization with
destination-aware scale coordination and transport of both representations.
It also describes fused conversion without an intermediate BF16 tensor and
distinct wire/GEMM scale layouts.

This is concrete prior for delayed numerical information, explicit format
ownership, fused conversion and paid synchronization. Reported validation is
the contributor's claim, not our reproduction. Preserving a fixed original
error allowance differs from reproducing a direct BF16 quantization. Whole-row
capability metadata cannot simply be treated as exact metadata for arbitrary
column slices. Applicability to inference or a banked convolution feeder
requires its own source-view and service analysis.
