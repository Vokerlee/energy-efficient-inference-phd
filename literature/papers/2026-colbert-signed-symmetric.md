# Signed Symmetric Quantization for Few-Bit Integers

- Citation key: `colbert2026signedsymmetric`.
- Authors: Ian Colbert; Eashan Dash; Pablo Monteagudo-Lago; Juan Amboage; Srinidhi N; Giuseppe Franco; Nicholas J. Fraser; Arun Ramachandran.
- Version: arXiv2607.08779v2, 29 November 2026.
- Source: [primary text](https://arxiv.org/html/2607.08779v2).
- Reviewed: 13 December 2026; Sections3–4, Lemma4.2, Theorem4.3, Corollary4.6, Theorem4.8 and AppendixA.5. Other proofs, implementation and experiments not independently audited or reproduced.

## Mechanism

For the full signed alphabet, choosing the scale's sign assigns its extra endpoint to one tail. The paper separates rounding from clipping error and derives an exact fixed-magnitude MSE sign rule. Its absmax convention divides by the magnitude of the negative endpoint, unlike a narrow symmetric codebook.

## Comparison boundary

Theorem4.8 identifies a negative scale with a unit zero-point shift at the level of representable grids; pointwise equality explicitly excludes midpoint ties. Equal codebooks or equal absolute errors therefore do not establish equal decoded data under integer RNE.

This is an existing comparator for polarity selection, not evidence that a narrow symmetric activation quantizer benefits from changing sign. Fixed-vector weight reconstruction, interval-wide runtime guarantees, reference-error acquisition and receiver arithmetic remain different contracts. Deployment-cost observations do not make the decision or its statistics free on another architecture.
