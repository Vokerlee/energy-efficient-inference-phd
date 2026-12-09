# Fast Quantized Johnson–Lindenstrauss Transforms

- Citation key: `korakitis2026fastqjl`.
- Authors: Angelos Korakitis; Vasileios Nakos.
- Version: arXiv2610.16289v1, 12 October2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.16289v1).
- Reviewed: 2026-12-09; Sections3–5, including estimator definitions and theorem statements. Complete appendix proofs not audited; no reproduction.

## Mechanism and comparison boundary

Combines Hadamard transforms with a Gaussian diagonal, then adds dithering or
a permutation. The constructions preserve asymmetric sign/real sketches while
reducing transform work to O(d log d). Keys still require scalar norm metadata.

Correct Gaussian marginals alone do not ensure concentration: Proposition1
gives a dependent-row counterexample. P-FQJL's concentration result imposes
an upper bound on sketch dimension as well as a lower requirement. D-FQJL
has a separate dither-dependent tradeoff. Check these conditions at actual
head sizes rather than treating asymptotic statements as an operational bound.

This is a strong prior for cheap projection mechanisms. An ordinary Hadamard
substitution does not automatically inherit Gaussian unbiasedness. The paper
does not establish native FP8 rounding guarantees, fixed-array correction
packing, or an end-to-end video energy benefit. Transform pipelines, finite
formats and shared-randomness assumptions remain separate implementation questions.
