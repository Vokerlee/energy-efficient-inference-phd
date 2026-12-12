# Relational Cost Analysis

- Citation key: `cicek2017relcost`.
- Authors: Ezgi Çiçek; Gilles Barthe; Marco Gaboardi; Deepak Garg; Jan Hoffmann.
- POPL 2017, confirmed by the [primary project publication page](https://privacytools.seas.harvard.edu/publications/relational-cost-analysis-symposium-principle-programming-languages-popl).
- [Author-hosted primary paper](https://www.cs.cmu.edu/~janh/papers/CicekBGGH17.pdf).
- Reviewed 13 December 2026: Section 1, opening Section 2 cost judgments,
  and Sections 3.3–3.4 prose on unary/synchronous/asynchronous reasoning,
  `nochange`, `case` and `switch`. Full typing derivations, soundness proofs,
  technical appendix and implementations were not audited.

## Existing apparatus and boundary

RelCost bounds the cost difference of two executions using input/program
relations. It combines relational reasoning with unary cost bounds; its
generic `switch` forgets refinements and subtracts independent cost bounds
when related continuations cannot be maintained. Other asynchronous rules
also exist, so branch divergence is not an expressiveness impossibility.

Comparing policies without accurately estimating each absolute cost is
therefore established methodology. Numerical-model changes can be encoded
as different programs, but sound floating-point relations, useful precision,
source acquisition and target-resource costs require additional justification.
This paper does not validate our numerical simulator or supply a cheap
tensor-derived certificate. No new framework or reproduced performance result
is claimed by applying its cost-difference perspective.
