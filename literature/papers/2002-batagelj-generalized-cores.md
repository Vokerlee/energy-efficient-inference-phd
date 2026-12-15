# Generalized Cores

- Citation key: `batagelj2002generalizedcores`.
- Vladimir Batagelj; Matjaž Zaveršnik. arXiv:cs/0202039v1,2002.
- [Primary preprint](https://arxiv.org/pdf/cs/0202039),
  [record](https://arxiv.org/abs/cs/0202039).
- Reviewed15December2026: Section2 definitions and Theorem2.1 proof,
  plus Section3.1 algorithm assumptions. The later journal version,
  implementation and empirical results were not audited.

## Established method and applicability

A monotone vertex property defines a generalized graph core. Repeatedly
deleting vertices below its threshold produces the uniquely determined
largest admissible set, independently of deletion order. Weighted neighbor
sums are among the paper's examples.

This is a direct prior for synthesizing mutually supporting numerical
actions. Once a numerical condition is translated into a monotone property,
peeling itself is an established method. The numerical translation, source
assumptions and actual preparation cost still require their own justification.

Theorem2.1 uses monotonicity. Section3's implementation discussion additionally
assumes a common empty-set property value; a vertex-dependent offset should
not inherit that operation bound without checking the assumptions. Finding
the largest admissible set does not solve a minimum-size action problem.
