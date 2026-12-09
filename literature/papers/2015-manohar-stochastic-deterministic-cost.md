# Comparing Stochastic and Deterministic Computing

- Citation key: `manohar2015stochasticcost`.
- Author: Rajit Manohar.
- Venue: IEEE Computer Architecture Letters 14(2), pp. 119–122, 2015.
- DOI: [10.1109/LCA.2015.2412553](https://doi.org/10.1109/LCA.2015.2412553).
- Source: [author preprint](https://csl.yale.edu/~rajit/ps/stochastic.pdf).
- Reviewed: 2026-12-09. **Focused primary reading**, representation cost, stochastic encoding and multiplication analysis. No hardware reproduced.

## Mechanism and limits

Compares representation and multiplication costs at matched error tolerance
and failure probability. Stochastic encoding is evaluated under declared random
sampling assumptions; communication and storage can overwhelm the inexpensive
logic operation.

This supplies a necessary baseline against inferring system efficiency from
one-gate multiplication. Its analysis does not prove that every deterministic,
low-discrepancy or application-specific unary architecture loses to every binary
array. Such systems still require matched numerical contracts and complete
conversion, state, interconnect and accumulation costs.
