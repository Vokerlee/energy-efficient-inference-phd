# Efficient Bound of Lipschitz Constant for Convolutional Layers by Gram Iteration

- Citation key: `delattre2023gramiteration`.
- Blaise Delattre; Quentin Barthélemy; Alexandre Araujo; Alexandre Allauzen.
  ICML, PMLR 202:7513–7532, 2023.
- [Published primary](https://proceedings.mlr.press/v202/delattre23a.html),
  [PDF](https://proceedings.mlr.press/v202/delattre23a/delattre23a.pdf).
- Reviewed 15 December 2026: Section 4.1 through Theorem 3 and Algorithm 2,
  Section 4.2 Proposition 2 and Algorithm 3, Appendix B.1 closing multiplicity
  qualification. Full proofs, gradients, code and experiments were not audited.

## Contribution and boundary

Repeated Gram products and rooted Frobenius norms produce spectral upper
bounds; Fourier blocks specialize the method to circular convolution.
Rescaling must be reversed in the final bound. The method is not matrix-free.
Appendix B.1 distinguishes linear convergence when the two largest singular
values coincide from the faster separated case.

## Relevance

This is a strong preparation-time norm-bound comparator. It does not supply
source-specific runtime error observations. Its algebraic upper bound also
does not certify every finite implementation's rounding. Preserve the
receiver domain, singular-value multiplicity and preparation work before
transferring convergence or cost claims to an adaptive precision controller.
