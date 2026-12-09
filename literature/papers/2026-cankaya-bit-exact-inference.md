# Bit-Exact AI Inference Verification Without Performance Tradeoffs

- Citation key: `cankaya2026bitexact`.
- Author: Naci Cankaya.
- Version: arXiv2606.00279v2, 2026-06-05.
- Source: [primary text](https://arxiv.org/html/2606.00279v2).
- Reviewed: 2026-12-09; **focused primary reading**, §§4.1–4.4, 5–6.

## Mechanism and limits

Emulates raw-product alignment, sequential K-block accumulation, library
dispatch, live fused accumulators, BF16 storage boundaries and special functions.
Whole-forward bitwise reproduction is therefore an existing capability.

The title's performance claim concerns avoiding restrictive settings in monitored
inference; software recomputation still has costs and sampling assumptions.
Reported finite agreement is distinct from an all-input arithmetic proof.
Inference-only scope, proprietary-kernel limitations and hardware-specific
profiles remain explicit. No implementation or reported result was reproduced.
