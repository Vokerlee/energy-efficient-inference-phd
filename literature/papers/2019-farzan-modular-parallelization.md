# Modular Synthesis of Divide-and-Conquer Parallelism for Nested Loops

- Citation key: `farzan2019modular`.
- Azadeh Farzan; Victor Nicolet. Extended author version, 2019;
  [arXiv record](https://arxiv.org/abs/1904.01031);
  [primary PDF](https://www.cs.toronto.edu/~victorn/papers/pldi19-extended.pdf).
- Reviewed 13 December 2026: introduction, Section 3 definitions, Section 4.1/4.2
  definitions, Section 5.1/Proposition 5.2, Section 6 complexity discussion,
  Lemma 6.6 statement and Theorem 6.7 statement/proof text. The preceding
  encoding lemmas, full metatheory, synthesis procedure and experiments were
  not independently audited or reproduced.

## Existing synthesis and information-cost apparatus

Auxiliary computation can lift a sequential function into a form admitting
parallel joins. Retaining the entire input supplies a trivial construction;
useful lifting must also satisfy complexity budgets. A matrix example uses an
adversarial preceding subproblem to expose different continuation queries and
establishes a subproblem-output space obstruction.

Thus synthesizing summaries, separating semantic existence from efficient
acquisition, and using later contexts in a retained-state lower bound are
established ideas. A native arithmetic construction still needs a specific
closed representation, rounding proof, context contract and paid interface.
Constant-size scalar assumptions require care when precision varies. Absence of
a floating-point example in the inspected passages does not prove that the
framework cannot express one. No native GPU or accelerator benefit follows
from this reading.
