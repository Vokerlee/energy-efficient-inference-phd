# On Lipschitz Regularization of Convolutional Layers using Toeplitz Matrix Theory

- Citation key: `araujo2021toeplitzlipschitz`.
- Alexandre Araujo; Benjamin Negrevergne; Yann Chevaleyre; Jamal Atif.
  AAAI 35(8):6661–6669, 2021. DOI `10.1609/aaai.v35i8.16824`.
- [Published primary PDF](https://cdn.aaai.org/ojs/16824/16824-13-20318-1-2-20210518.pdf).
- Reviewed 15 December 2026: Introduction, Toeplitz primer, Theorems 3–5,
  equations 14–16 and Algorithm 1. Supplemental proofs, training results and
  code were not independently audited or reproduced.

## Contribution and boundary

The paper bounds convolution operator norms through generating functions of
doubly-block Toeplitz matrices, including multiple input and output channels.
Its maximum-modulus computation uses a frequency grid. Equation 16 supplies
a sampling-dependent inflation: the sampled maximum by itself is not the
continuous supremum certificate.

## Relevance

This supplies an existing structured norm-bound comparator for activation
error propagation. A uniform operator bound and a source-specific receiving
error are different quantities. It does not by itself specify a cheap runtime
observer, native arithmetic fidelity, or energy savings. Preserve the actual
padding, polynomial degree, grid correction and finite coefficient errors
when using the bound in a numerical admission rule.
