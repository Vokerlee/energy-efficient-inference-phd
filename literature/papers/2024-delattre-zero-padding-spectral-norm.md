# Spectral Norm of Convolutional Layers with Circular and Zero Paddings

- Citation key: `delattre2024zeropaddingspectral`.
- Blaise Delattre; Quentin Barthélemy; Alexandre Allauzen.
  [Primary preprint v1](https://arxiv.org/html/2402.00240v1), 31 January 2024.
- Reviewed 15 December 2026: Sections III–VI, Theorems 3–6, Algorithms 1–3,
  Appendix C's convergence argument and Appendix D's filter/matrix relation.
  Other proofs, rescaled-layer guarantees and experiments were not audited.
- Source inspection only: repository revision
  [`7d11545`](https://github.com/blaisedelattre/lip4conv/tree/7d11545b0ce47999cddcf83394b92cb8f8e5b05e),
  `bounds.py` dispatch and `compute_delattre2024`,
  `spectral_rescaling.py::compute_spectral_rescaling_conv`. Nothing executed.

## Contribution and boundary

Extends Gram-based spectral bounds to zero padding and relates circular,
smaller-grid and zero-padded estimates. Algorithms restore their accumulated
rescaling. The inspected zero-padding implementation takes kernel and iteration
count without the image dimensions.

## Relevance and checks before reuse

This is an established preparation comparator, not a runtime activation-error
observer. Separate an exact finite-matrix Gram sequence from a filter-based
envelope that relaxes boundaries. Convergence, singular-value multiplicity,
native rounding and each grid correction require their own checks. The review
does not adopt every convergence claim as a certified property of the code,
nor assert a reproduced counterexample or a general failure of its bounds.
