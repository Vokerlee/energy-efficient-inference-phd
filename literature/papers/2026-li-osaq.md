# OSAQ: Outlier Self-Absorption for Accurate Low-bit LLM Quantization

- Citation key: `li2026osaq`.
- Authors: Zhikai Li; Zhen Dong; Xuewen Liu; Jing Zhang; Qingyi Gu.
- Version: arXiv:2605.04738v1,6May2026; preprint.
- Source: [primary text](https://arxiv.org/html/2605.04738v1).
- Reviewed: 2026-12-12. **Focused primary reading**: Sections3–5 through Equation11. Full experiments and appendix proofs not reproduced.

## Mechanism and comparison boundary

OSAQ constructs additive weight changes from low-curvature Hessian directions
and minimizes a surrogate for the transformed weight range. Directions are
selected by accumulated small eigenvalue energy; coefficients use a
softmax-weighted quadratic objective with regularization.

The stated loss-invariance motivation uses a second-order Taylor approximation.
Near-zero selected eigenvalues are not exact null directions, and vanishing
quadratic change alone does not remove higher-order terms. Do not promote
that motivation to an all-input functional identity.

Additive range reduction in an approximate null space is direct prior.
Prepared weight changes differ from live activation changes in the exact
kernel of a fixed receiving matrix. That distinction is a comparison question,
not proof that a hardware activation algorithm is new or useful.
