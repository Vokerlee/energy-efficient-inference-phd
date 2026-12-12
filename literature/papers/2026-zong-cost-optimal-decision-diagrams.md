# Cost-Optimal Decision Diagrams for Stochastic Boolean Function Evaluation

- Citation key: `zong2026costoptimal`.
- Authors: Xia Zong; Tuomo Lehtonen; Jussi Rintanen.
- Publication status: arXiv preprint 2606.24672, version 1, 23 June 2026.
- Source: [primary text](https://arxiv.org/html/2606.24672v1).
- Reviewed: 2026-12-12. Focused Section 3 problem/Definitions 1–3 and Section 5 algorithm/caching description; correctness and complexity proofs, appendix algorithms and reported performance not audited or reproduced.

## Established apparatus and comparison boundary

The model assigns observation costs to Boolean variables and obtains their
conditional probabilities from a joint distribution. A decision diagram
must determine the supplied formula; branch-and-bound search uses pruning
and caching to minimize expected observation cost. Dependence between
observations is therefore not by itself absent from modern function-evaluation
models.

The supplied probability model and predicate are part of the instance.
Numerical predicate construction, probability acquisition, physical grouped
reads and decision execution require separate cost arguments. The inspected
formulation does not directly establish a small or inexpensive hardware
controller. This review does not certify the search implementation or infer
its scalability for tensor inputs.
