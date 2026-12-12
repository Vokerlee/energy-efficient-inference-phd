# High Performance Correctly Rounded Math Libraries for 32-bit Floating Point Representations

- Citation key: `lim2021rlibm32`.
- Authors: Jay P. Lim; Santosh Nagarakatte.
- PLDI 2021, pp. 359–374; DOI [10.1145/3453483.3454049](https://doi.org/10.1145/3453483.3454049).
- [Primary preprint](https://people.cs.rutgers.edu/~sn349/papers/rlibm32-pldi-2021-preprint.pdf); [extended text, arXiv:2104.04043v1](https://arxiv.org/html/2104.04043v1).
- Reviewed 13 December 2026: primary preprint title/citation and extended
  introduction, Sections 3.1–3.2 and Algorithms 1–2. Later synthesis algorithms,
  appendices and performance were not audited or reproduced.

## Existing output-based approximation apparatus

RLibm computes oracle outputs and rounding intervals, then synthesizes
polynomials constrained to those intervals. Reduced intervals account for
finite range reduction and monotone output compensation. Shared reduced
inputs require compatible constraints.

Consequently, approximating an observable instead of its real-valued precursor
and composing rounding-cell constraints are established ideas. This reading
does not establish a cheap live GEMM enclosure, preserve adaptive controller
history, or certify an arbitrary custom arithmetic reference. Those require
separate semantics and paid observations. Correctly rounded elementary
functions target real-function rounding; matching a specified finite GEMM
sum tree is a different reference contract. That distinction alone does not
establish research novelty.
