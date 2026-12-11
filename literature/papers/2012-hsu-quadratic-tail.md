# A tail inequality for quadratic forms of subgaussian random vectors

- Citation key: `hsu2012quadratic`.
- Authors: Daniel Hsu; Sham M. Kakade; Tong Zhang.
- Publication: Electronic Communications in Probability 17, paper 52, 1–6 (2012).
- Source: [author-hosted published paper](https://www.cs.columbia.edu/~djhsu/papers/quadratic-ecp.pdf); [DOI](https://doi.org/10.1214/ECP.v17-2079).
- Reviewed: 2026-12-02; refreshed 2026-12-11. Status: **full-text focused reading**.
- Reading focus: Sections 1–2, Theorem 2.1, Remarks 2.2–2.3 and proof equations (2.2)–(2.5); published version supersedes the earlier arXiv manuscript.

## Result and relevance

Bounds the upper tail of the squared norm of a fixed linear transformation
of a jointly subgaussian vector. The centered result depends on the trace,
squared trace term and spectral norm of its Gram matrix, with explicit
probability constants. The assumptions concern a vector moment-generating
function; covariance or an average zero error alone is insufficient.

This is established probability theory, potentially useful when evaluating
randomized numerical observers or stochastic quantization errors. A cheaper
norm-bound surrogate must be proved conservative before replacing the terms.

## Transfer boundary

The paper supplies no neural quantizer, activation controller, hardware cost
or task-quality guarantee. Conditioning on current activations, rounding bias,
shared random bits, adaptive feedback, finite RNG resolution and accumulation
rounding need separate arguments. Deterministic rounding errors cannot simply
be treated as independent centered noise. Static-weight metadata and local
risk bounds would not themselves certify a complete network's final output.
No controller or numerical result has been reproduced from this source.

## MGF refresh

Remark 2.3 preserves a Gaussian comparison before the convenient closed tail
formula is applied. This supports a separately derived scalar Chernoff
calibration for a declared sign-probe law. It does not replace integer sign
coefficients with Gaussian coefficients or establish an adaptive hardware
observer. Numerical calibration tables still need matched finite contracts.
