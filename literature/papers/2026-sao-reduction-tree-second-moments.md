# A Second-Moment Theory for Floating-Point Reduction Trees

- Citation key: `sao2026reductionmoments`.
- Piyush Sao, Narasinga Miniskar, Pedro Valero-Lara, Keita Teranishi,
  Sudip Seal. arXiv:2607.18758v1, 21 July 2026; preprint.
- [Primary text](https://arxiv.org/html/2607.18758),
  [metadata](https://arxiv.org/abs/2607.18758).
- Focused reading, 15 December 2026: Sections 2.1–2.2, selected kernel/tree
  discussion, Sections 4.1–4.2 and 8.2. Code and experiments unaudited.

## Existing apparatus and transfer boundary

The framework links reduction structure and operand statistics to second
moments, with a GEMM Gram-kernel contraction. It distinguishes exact
conditionally unbiased stochastic rounding from a calibrated nearest-rounding
approximation; subtree independence and ensemble assumptions are explicit.

Tree/statistics-aware numerical modeling is established prior. Its MSE
predictions do not certify every current tensor, code or adaptive decision.
Dense Gram formation is paid, and tensor-core arithmetic needs extraction
and validation. No reported result was reproduced or transferred to target energy.
