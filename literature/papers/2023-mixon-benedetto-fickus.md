# Three proofs of the Benedetto–Fickus theorem

- Citation key: `mixon2023threeproofs`.
- Authors: Dustin G. Mixon; Tom Needham; Clayton Shonkwiler; Soledad Villar.
- Publication: *Sampling, Approximation, and Signal Analysis*, 2023, pp. 371–391.
- DOI: [10.1007/978-3-031-41130-4_14](https://doi.org/10.1007/978-3-031-41130-4_14).
- Inspected version: [arXiv2112.02916v1](https://arxiv.org/html/2112.02916v1),
  6 December 2021; reviewed 12 December 2026.
- Reading scope: Introduction, Proposition 1 and its displayed proof,
  Proposition 2 and accompanying scope discussion. The later three proofs,
  optimization implementations and applications were not independently audited.

## Established result

For a matrix with unit-norm columns, the frame potential is the squared
Frobenius norm of its Gram matrix. Proposition 1 gives the Welch lower bound
`n²/d`, with equality for unit-norm tight frames. Its proof subtracts the
scaled identity from the frame operator and uses nonnegativity of the
squared Frobenius norm. When `n<d`, the introductory discussion gives the
stronger elementary bound `n`, attained by orthonormal columns.

Proposition 2 states the absence of spurious local minimizers. The chapter
focuses on the complex case and discusses transfer of particular arguments
to the real case. This reading does not reproduce those later proofs.

## Use and limits

Trace/rank/Frobenius arguments in a receiving-error descriptor have a
classical foundation. In particular, applying Cauchy–Schwarz to the nonzero
eigenvalues of a positive semidefinite matrix gives
`tr(K²)>=tr(K)²/rank(K)`. This elementary ingredient should not be presented
as a new hardware-observer theorem.

The chapter's normalized-column problem is not the same problem as
distinguishing permuted finite source words after an arbitrary receiver.
It supplies a comparison for one algebraic ingredient, not a proof of a
source-statistic ambiguity bound, its finite-word realization, observer
acquisition costs or a neural precision policy. A proposed specialization
still needs its own assumptions, proof and novelty comparison.
