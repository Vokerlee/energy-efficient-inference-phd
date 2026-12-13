# Conic Certification of Transformer Attention

- Citation key: `ataei2026conicattention`.
- Author: Masoud Ataei.
- Version: arXiv2611.00585v1,31October2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.00585v1).
- Reviewed13December2026: Definition1, Theorem7, Theorems9/12, Proposition17 and complexity restrictions. Full proofs/code/results not audited or reproduced.

## Existing apparatus and boundary

Already supplies a theory of directional attention-output certification, including
tractable fixed-query cases, varying-query box hardness and second-order conic
relaxation gaps. Fixed-query separability uses jointly attainable score/value
pairs; independently bounding scores and values loses information.

Per-operation relaxations can pay a sum of maxima instead of one coupled
maximum. Therefore coupled output geometry or a certification apparatus alone
is not an unexplored contribution. Its continuous perturbation specification
is different from native quantizer branches or execution-resource comparisons.
Preprocessing, conic solving and numerical-kernel correspondence remain separate
obligations; a polynomial exact solver is not automatically a cheap live observer.
