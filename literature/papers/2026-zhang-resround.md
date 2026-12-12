# ResRound: Improving Native NVFP4 Training via Sparse Activation Residuals and Activation-Aware Weight Rounding

- Citation key: `zhang2026resround`.
- Authors: LuHan Zhang; Xinrui Yang; Shaohuai Shi.
- Source: [arXiv2612.11732v1](https://arxiv.org/html/2612.11732v1), preprint.
- Date caveat: the primary record reports 6 September 2026 despite its December-style identifier; unresolved.
- Reading: Sections 4.1–4.3; Appendices C–E and F attribution, 2026-12-12; unreproduced.

## Mechanism and comparison boundary

Current mean/variance select sparse BF16 activations around a dense NVFP4
path. A normal-reference threshold does not guarantee its nominal density.
Fused preparation, bounded in-kernel correction and an overflow path preserve
all selections; overflow can require repacking and recomputation.

Weight-rounding construction uses sampled activation Grams and amortization;
its guard concerns sampled reconstruction, not unseen outputs or formal
finite-arithmetic equivalence. Matched fused controls isolate construction cost.

This is direct prior for live statistics, dense-low/sparse-high computation
and fused metadata. Training, GPU overlap, master-weight access and irregular
correction differ from a standalone inference array. They cannot be treated
as free scalar hardware or transferred into chip-energy claims.
