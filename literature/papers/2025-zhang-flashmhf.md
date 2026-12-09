# Flash Multi-Head Feed-Forward Network

- Citation key: `zhang2025flashmhf`.
- Authors: Minshen Zhang; Xiang Hu; Jianguo Li; Wei Wu; Kewei Tu.
- Version: arXiv:2512.06989v1, 7 December 2025.
- Source: [primary text](https://arxiv.org/html/2512.06989v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 3.1–3.2 and Appendix A forward schedule; kernels/training not reproduced.

## Mechanism and comparison boundary

Changes the FFN into narrow heads with learned combinations of parallel
sub-networks. Its fused schedule accumulates narrow head outputs on chip
while iterating over intermediate blocks, avoiding an HBM intermediate.

This is an architectural/training change, not a demonstrated drop-in rewrite
of an arbitrary unchanged SwiGLU or spatial GLUMBConv checkpoint. Generic
blockwise fusion and bounded accumulators are nevertheless strong prior art.
A fit restriction for one sequence tile does not prove that every smaller
tile, split output or recomputation schedule is impossible. Their additional
weight reads and partial states need pricing.

The current repository calls a later version FlashFFN. This review pins the
earlier paper actually read; it does not claim an audit of every later change.
