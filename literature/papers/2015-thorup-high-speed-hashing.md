# High Speed Hashing for Integers and Strings

- Citation key: `thorup2015highspeedhashing`.
- Author: Mikkel Thorup.
- Version: arXiv:1504.06804v9, 9 May 2020; first posted 26 April 2015.
- Sources: [primary HTML](https://arxiv.org/html/1504.06804v9), [primary PDF](https://arxiv.org/pdf/1504.06804v9).
- Reviewed: 2026-12-15. **Focused primary reading:** Section 3 strong-universality definition; Section 3.3/equation 16, Fact 3.4, Theorem 3.5 with proof and Lemma 3.6. Vector-hashing proofs, implementations and timing claims were not audited or reproduced.

## Relevant prior and boundary

Strong multiply-add-shift yields pairwise-uniform outputs using sufficiently wide arithmetic and high-bit extraction. The proof explicitly tracks the least significant set bit of the key difference. Repairing a finite affine generator by adding guard bits is therefore established hashing machinery.

Uniform marginal thresholds alone do not supply joint rounding guarantees. A neural transfer must retain the actual seed law, word widths, input independence and rounding probabilities. Hashing efficiency on a word processor does not determine accelerator energy or throughput.
