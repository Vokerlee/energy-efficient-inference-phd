# Error Credits: Resourceful Reasoning about Error Bounds for Higher-Order Probabilistic Programs

- Citation key: `aguirre2024errorcredits`.
- Authors: Alejandro Aguirre; Philipp G. Haselwarter; Markus de Medeiros; Kwing Hei Li; Simon Oddershede Gregersen; Joseph Tassarotti; Lars Birkedal.
- Publication: PACMPL 8, ICFP, article 246, 2024; DOI10.1145/3674635.
- Source: [primary text, arXiv2404.14223v2](https://arxiv.org/html/2404.14223v2).
- Reading: focused introductory composition examples, Section 3 credit/sampling rules and Section 6.2 adequacy, 2026-12-11; mechanization not rerun.

## Mechanism and relevance

Eris treats failure-probability bounds as composable resources. Credits may depend on computed values; sampling rules redistribute them while preserving expectation. Generic adaptive risk budgeting, union-bound composition and expectation-dependent accounting are established foundations, not new neural-precision contributions.

A runtime numerical controller can use such reasoning to organize local probability contracts, but it must separately prove each arithmetic contract, seed assumptions and magnitude-error propagation. Error probability is distinct from error norm. The partial-correctness Eris logic does not charge nontermination; the total-correctness variant has a different guarantee.

This paper does not supply quantization statistics, a tiled matrix datapath or an energy-effective controller. Conversely, its broader language scope does not resolve those hardware-specific questions. No generic proof assistant or new logic is justified merely because the numerical prototype needs compositional guarantees.
