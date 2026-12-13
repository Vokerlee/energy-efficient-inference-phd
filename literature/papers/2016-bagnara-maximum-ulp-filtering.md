# Exploiting Binary Floating-Point Representations for Constraint Propagation

- Roberto Bagnara, Matthieu Carlier, Roberta Gori, Arnaud Gotlieb.
- INFORMS Journal on Computing 28(1), 31–46 (2016);
  [DOI](https://doi.org/10.1287/ijoc.2015.0663).
- Inspected [unabridged primary v4](https://arxiv.org/pdf/1308.3847v4),
  31 July 2015; [institutional metadata](https://arpi.unipi.it/handle/11568/784269).
- Reviewed 2026-12-13: Definitions 3–4, Theorem 2 statement/opening proof and
  stated zero/infinity restrictions. Other proofs, implementation and evaluation not audited.

## Established numerical construction

Maximum-ULP filtering exploits binary significands and exponents to narrow
arithmetic constraint domains. A selected native value maximizes an addition
projection bound over a same-sign interval without enumerating its words.
The treatment includes subnormals and distinguishes this filtering from
classical interval propagation.

## Research boundary

Native representation structure and extremal witness selection are established
analysis tools. A proposed quantizer-source classification must establish its
own predicates and quantifiers; it cannot claim general novelty from using
source-word gaps. Different numerical constraints and score observations need
separate proofs. Compare the later
[IEEE filtering contracts](2022-bagnara-floating-constraint-propagation.md).
