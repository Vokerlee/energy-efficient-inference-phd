# On products and powers of linear codes under componentwise multiplication

- Citation key: `randriambololona2014codepowers`.
- Hugues Randriambololona. Pinned arXiv1312.0022v3, 14 October 2014.
- [Primary PDF](https://arxiv.org/pdf/1312.0022v3).
- Focused reading, 15 December 2026: definitions 1.1–1.5; Theorem 2.32,
  Corollary 2.33, Theorem 2.35 and Corollary 2.36 with nearby proofs,
  printed pages 23–25. Supporting earlier lemmas and later sections were not
  independently audited; no implementation or proof assistant was run.

## Existing structural apparatus

The paper formalizes componentwise products of codes. Power dimensions are
nondecreasing; their stabilization is equivalent to generation by words with
disjoint supports. This supplies an existing route from a proved product
closure to a structural decomposition.

For numerical rounding, the additional obligation is to derive that closure
from the actual source alphabet and permitted output choices. Code structure
alone provides neither a receiving-error guarantee nor an accelerator cost
result. An unbounded-lattice argument must not be transferred to finite or
adjacent hardware choices without justification.
