# CoopQ: Cooperative Game Inspired Layerwise Mixed Precision Quantization for LLMs

- Citation key: `zhao2026coopq`.
- Authors: Junchen Zhao; Ali Derakhshan; Jayden Hyman; Junhao Dong; Sangeetha Abdu Jyothi; Ian Harris.
- Publication: Findings of ACL 2026, pages 7566–7578; method reviewed in arXiv:2509.15455v2, 2025-12-12.
- Source: [publisher](https://aclanthology.org/2026.findings-acl.373/); [reviewed method](https://arxiv.org/html/2509.15455v2).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: Methods, equations 1–13, and estimation/evaluation dataset separation.
- Version note: v1 was *IMPQ: Interaction-Aware Layerwise Mixed Precision Quantization for LLMs*, with a different author list; it is not an additional independent method.

## Contribution and relevance

SPQE progressively lowers layer weight precision along sampled permutations,
measuring marginal negative-log-likelihood changes. CoopQ uses their covariance
as an interaction proxy, applies diagonal shrinkage, and optimizes a quadratic
loss surrogate under a memory budget. Binary 2/4-bit choices and pairwise
products are converted to a mixed-integer linear program. Estimation uses C4;
final language-model evaluation uses WikiText-2.

## Comparison boundary

The covariance is a practical proxy, not a directly measured Hessian or exact
causal error-propagation operator. It requires repeated offline evaluations
and a solver; this is not an autonomous per-vector activation controller.
Nevertheless, interactions must be included in the prior-art comparison of
data-guided precision selection. Changing the target model or budget alone
does not establish a new allocation algorithm. Results were not reproduced.
