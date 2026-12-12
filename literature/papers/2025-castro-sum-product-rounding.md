# Error Analysis of Sum-Product Algorithms under Stochastic Rounding

- Citation key: `castro2025sumproduct`.
- Authors: Pablo de Oliveira Castro; El-Mehdi El Arar; Eric Petit; Devan Sohier.
- Publication: SIAM Journal on Scientific Computing47(6),B1481–B1502,2025; DOI10.1137/24M1710966.
- Sources: [journal record](https://doi.org/10.1137/24M1710966); [reviewed primary preprint](https://arxiv.org/html/2411.13601v2).
- Reviewed: 2026-12-11. **Focused primary reading**: Section2, Section3 construction and multiplication assumptions, Section5. Versionv2 submitted28August2025; ignore the HTML's generated2026 title-date artifact. Journal proof differences and experiments not reproduced.

## Mechanism and assumptions

Constructs rounding-error martingales recursively for sum/product DAGs with
multilinear numerical errors, enabling probabilistic forward bounds. Reused
intermediates are supported under the stated multiplication restrictions.
The structural condition excludes a shared noisy ancestor in both operands
of a product; it is a sufficient analysis condition, not a theorem that
every excluded program has nonzero bias.

Section5 already separates martingale and predictable drift, including
nonlinear/squared-error terms. Generic error ownership, reuse-induced bias
and drift decomposition are established concepts.

## Transfer boundary

Relevant to shared activation quantization, gated products and matrix
arithmetic. Independent fresh rounding, finite probability resolution and
the reference execution must be specified. A graph restriction failing does
not itself invalidate an implementation or prove a useful correction exists.
The inspected result supplies no inexpensive runtime neural precision policy;
its scalar relative-error analysis also requires nonzero reference results.

## Predictable drift and observation cost

Primary refresh, 2026-12-12: Section5 and Equation12. Splitting nonlinear
rounding error into a martingale and predictable drift is already established;
squaring an error-bearing value contributes drift. Predictability in the
probabilistic filtration does not make that drift cheap or available to a
hardware controller before a receiving product. A proposed scalar-statistic
implementation needs its own computable enclosure and cost. The section's
framework does not automatically supply such an implementation, nor does a
local drift correction establish final-network error reduction. Limited-random-
bit source bias must remain part of the original-input reference contract.
