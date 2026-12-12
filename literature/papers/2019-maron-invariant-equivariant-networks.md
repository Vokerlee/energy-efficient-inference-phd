# Invariant and Equivariant Graph Networks

- Citation key: `maron2019invariant`.
- Authors: Haggai Maron; Heli Ben-Hamu; Nadav Shamir; Yaron Lipman.
- Publication: ICLR 2019.
- Source: [primary text, version 2](https://arxiv.org/html/1812.09902v2).
- Reviewed: 2026-12-12. Focused Section 3, Propositions 1–2 and Theorem 1, plus Section 5 multi-node-set formulation; appendix dimension proofs, implementations and experiments not audited or reproduced.

## Established apparatus and comparison boundary

Permutation-invariant and equivariant linear tensor maps are characterized
through fixed-point equations. Coefficients are constant on the appropriate
index-equality classes, giving explicit invariant bases. The multi-node-set
extension treats several independently permuted index sets.

Thus deriving coefficient constraints or an invariant basis from a permutation
action is established mathematics. It cannot itself establish a new numerical
observer theory. Applying it to a receiving-error quadratic form requires
specifying what is permuted, which coefficients remain fixed, and the
admissible residual domain. Exact-real symmetry also does not automatically
hold for a rounded streaming statistic. The inspected results do not supply
finite-arithmetic error guarantees, physical acquisition costs or a runtime
precision-selection policy.
