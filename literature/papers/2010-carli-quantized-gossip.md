# Gossip consensus algorithms via quantized communication

- Citation key: `carli2010quantizedgossip`.
- Ruggero Carli; Fabio Fagnani; Paolo Frasca; Sandro Zampieri.
- Automatica 46(1), 70–80, 2010;
  [publisher metadata](https://www.sciencedirect.com/science/article/pii/S0005109809004932),
  DOI [10.1016/j.automatica.2009.10.032](https://doi.org/10.1016/j.automatica.2009.10.032).
- Reviewed 13 December 2026: [primary arXiv v2](https://arxiv.org/pdf/0907.0748v2),
  introduction, Sections 2.1–2.2/Lemma 2.1 and update rules, Section 5.2/Theorem
  5.2 statement/proof text, and Section 6 discussion. Complete proof dependencies,
  implementations and experiments were not independently audited or reproduced.

## Existing quantized-state convergence and design comparisons

The paper compares deterministic and probabilistic quantizers together with
different locations of exact and quantized state in averaging updates. Random
rounding and compensation therefore already have a substantial dynamical-systems
literature; their properties depend on the exact update rule.

Its network consensus problem differs from coupling two numerical executions of
one input-driven controller. Averaging rounded states is also different from
rounding their average. The inspected results do not directly supply our
matrix-feeder score, source-error contract or full hysteretic-state guarantee.
Conversely, an adaptive-controller application alone is not a new convergence
theory. Retain the graph, random-edge and quantization assumptions when reusing
any theorem.
