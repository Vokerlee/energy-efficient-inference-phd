# Time and space efficient generators for quasiseparable matrices

- Citation key: `pernet2018quasiseparable`.
- Clément Pernet; Arne Storjohann.
- Journal of Symbolic Computation 85 (2018), 224–246.
- DOI: `10.1016/j.jsc.2017.07.010`.
- [Version inspected](https://arxiv.org/html/1701.00396v2),
  arXiv:1701.00396v2, 21 October 2019.
- Focused reading, 15 December 2026: introduction, Definition 1 and the
  Sequentially Semiseparable representation discussion. Later generator
  algorithms, complexity proofs and implementations were not audited.

## Existing apparatus and research relevance

Ranks across strictly triangular cuts characterize quasiseparable order.
Sequential generators represent these matrices through small vectors and
transition matrices; the introduction describes established structured
matrix operations. Thus low-dimensional state for causal linear feedback
has a substantial prior foundation.

This supports analysis of the state needed to retain past quantization
corrections. It does not establish a new quantizer, a native register-bit
minimum, a finite-precision stability guarantee or an unrestricted arithmetic
lower bound. Rank, generator storage, construction cost and operation count
remain distinct. An arbitrary nonlinear controller or fixed-word realization
requires additional analysis. No algorithm was reproduced in this reading.
