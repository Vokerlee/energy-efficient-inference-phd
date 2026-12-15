# Know What You Need: Efficient Activation Checkpointing

- Citation key: `ahmed2026keap`.
- Danyal Ahmed, Edouard Oyallon. NeurIPS 2026;
  arXiv:2611.09614v1, 6 November 2026.
- [Primary text](https://arxiv.org/pdf/2611.09614),
  [metadata](https://arxiv.org/abs/2611.09614).
- Focused reading, 15 December 2026: Sections 3.1–3.2, Section 3.3
  statistics/grouping opening and Appendix A.1 proof. Other appendix proofs,
  kernels and experiments not independently audited.

## Existing apparatus and transfer boundary

KEAP uses first-forward information for selective activation recomputation.
Its stochastic gradient guarantee evaluates local Jacobians at exact forward
checkpoints with independent block masks. Deterministic top-k is a distinct,
biased variant.

Approximate recovery guided by saved statistics is established. The inspected
guarantee does not supply free exact anchors in one-pass inference or native
unbiasedness after rounding. Group service, statistics and storage costs still
matter; no reported GPU result was reproduced or transferred to target energy.
