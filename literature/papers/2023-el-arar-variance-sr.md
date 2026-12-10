# Stochastic Rounding Variance and Probabilistic Bounds: A New Approach

- Citation key: `elarar2023variance`.
- Authors: El-Mehdi El Arar; Devan Sohier; Pablo de Oliveira Castro; Eric Petit.
- Version: arXiv2207.10321v3, 5 June 2023; originally submitted 2022.
- Source: [primary text](https://arxiv.org/html/2207.10321v3).
- Reading: full-text focused, Sections 2.3, 3 and 4.2, 2026-12-10; results unreproduced.

## Mechanism and comparison boundary

Derives variance bounds for stochastic-rounding arithmetic and converts them into probabilistic error bounds using the Bienaymé–Chebyshev inequality. Applications include inner products and Horner evaluation under the declared rounding/error model.

Variance-based precision reasoning and probability-dependent error budgets are prior art. The analysis treats arithmetic-operation rounding, which must be distinguished from rounding a fixed activation tensor before an exact receiving product. Mean independence, finite probability resolution and the implemented random law require explicit checking. It does not by itself establish a low-overhead current-input activation-width controller, network-quality guarantee, or target energy benefit. No theorem or numerical experiment was independently reproduced in this reading.
