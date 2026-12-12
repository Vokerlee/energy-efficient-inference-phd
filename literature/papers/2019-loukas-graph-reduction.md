# Graph Reduction with Spectral and Cut Guarantees

- Citation key: `loukas2019reduction`.
- Author: Andreas Loukas.
- Publication: *Journal of Machine Learning Research* 20(116), 1–42, 2019.
- Sources: [journal record](https://www.jmlr.org/papers/v20/18-680.html),
  [published PDF](https://www.jmlr.org/papers/volume20/18-680/18-680.pdf).
- Reading: Definition 5; Section 3.1 Definition 11 and Corollary 12;
  Section 4.1 Proposition 17; Appendix A.9 opening scope and Lemma 22
  statement, reviewed 12 December 2026. Remaining proofs, implementation
  and experiments were not independently audited or reproduced.

## Established result and important scope

Restricted spectral approximation bounds the reconstruction discrepancy
`||x-P⁺Px||L` relative to `||x||L` on a declared subspace. It implies a
corresponding norm-preservation guarantee. The multilevel construction
controls accumulated distortion through a product of local factors.

The algorithms are framed as Laplacian-consistent graph coarsening.
However, Appendix A.9 explicitly extends its analysis to arbitrary positive
semidefinite matrices when the projection image contains the original
nullspace. Consequently, calling a receiving matrix's Gram merely
“non-Laplacian” is insufficient to exclude this prior.

## Use and boundary

Partition-based approximation of receiving-error quadratics needs comparison
with this established reduction apparatus. Preserve its subspace,
projection, nullspace and multilevel assumptions before transferring bounds.

Recovering a scalar quadratic from nonlinear source moments is a different
observation contract from reconstructing a projected source vector. A small
moment representation does not contradict a rank barrier for linear source
reconstruction. Conversely, changing the observation contract alone does not
establish a useful new method. Any claimed benefit must include moment
acquisition, finite arithmetic, retained coefficients, routing and service costs.
