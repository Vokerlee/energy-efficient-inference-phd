# Gradient-based Hyperparameter Optimization through Reversible Learning

- Citation key: `maclaurin2015reversiblelearning`.
- Dougal Maclaurin, David Duvenaud, Ryan Adams. ICML, PMLR 37,
  2113–2122, 2015.
- [Proceedings and metadata](https://proceedings.mlr.press/v37/maclaurin15.html),
  [primary text](https://arxiv.org/html/1502.03492).
- Focused reading, 15 December 2026: Sections 2.2–2.3 and Algorithm 3,
  arXiv v3; code and experiments not independently audited.

## Existing apparatus and transfer boundary

Exact real reversal fails after finite-precision information loss. The paper
retains discarded information while reversing momentum updates, and uses
a numerical variable as part of the information buffer.

Auxiliary recovery bits and numerical information carriers are therefore
established mechanisms. Transferring them to a matrix response requires its
actual rounding, legal inverse, retained-state lifetime and complete cost;
real invertibility alone is insufficient. No implementation was reproduced.
