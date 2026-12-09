# Low-Cost Stochastic Number Generators for Stochastic Computing

- Citation key: `salehi2020lowcostsng`.
- Author: Sayed Ahmad Salehi.
- Venue: IEEE Transactions on VLSI Systems 28(4), pp. 992–1001, 2020.
- DOI: [10.1109/TVLSI.2019.2963678](https://doi.org/10.1109/TVLSI.2019.2963678).
- Source: [author manuscript](https://arxiv.org/pdf/2001.02077).
- Reviewed: 2026-12-09. **Focused primary reading**, §§II–III and the generalized search description. Circuit results not reproduced.

## Mechanism and limits

Shares an LFSR through output-bit permutations. A permutation search minimizes
pairwise stochastic computing correlation, with a similarity surrogate to make
larger searches tractable. It compares converter variants and application error.

Cheap RNG sharing and correlation-aware generator selection are established.
Minimum average pairwise correlation is not an identity with independent random
words, nor a bound on every signed dot product's tail probability. Conversely,
a generic finite-field generator is not automatically a better circuit: XOR
logic, seed generation, comparators, fanout and temporal dependence remain paid
costs. The actual decoder and sequence pairing must be compared.
