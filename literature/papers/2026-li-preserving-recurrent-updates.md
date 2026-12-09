# Preserving Updates in Low-Bit Recurrent State Quantization

- Citation key: `li2026preservingupdates`.
- Authors: Haotian Li; Liran Dong; Kaicheng Xiao; Guoliang Xing.
- Publication/version: arXiv:2610.15709v1, 2026-10-11; preprint.
- Source: [primary text](https://arxiv.org/html/2610.15709v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2–3, including merge/refit equations; SVD implementation and full evaluation not reproduced.

## Mechanism and comparison boundary

Connects coherent recurrent error to small updates lost during rounding.
A low-rank bypass accumulates updates; at merges, sufficiently small elements
are retained through a rank-truncated approximation. Bounded directional
rounding adjusts harmful reversals toward the intended update, even when
instantaneous rounding error increases.

Preserving update magnitude/direction and carrying structured residuals are
already concrete mechanisms. Rank truncation uses randomized SVD, so its work
and storage are not a free hardware statistic. Refit grids can move an old state
element even without a useful update in that coordinate. The method motivates
trajectory-aware comparisons; local MSE alone need not predict task quality.
Reported decoding gains were not reproduced.
