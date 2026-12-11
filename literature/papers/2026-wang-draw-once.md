# Draw Once: Coupled Stochastic Rounding for RL Post-Training

- Citation key: `wang2026drawonce`.
- Authors: Chuyue Wang; Shi Wang.
- Version: arXiv2611.39082v1, 28 November 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.39082v1).
- Reading: focused Sections 3.1–3.4, Proposition 1, Theorem 1 and Algorithm 1, 2026-12-11; experiments unreproduced.

## Mechanism and relevance

One permanent random threshold per weight couples successive low-precision exports. For fixed master values, the resulting monotone coupling minimizes convex costs of exported-value movement. A fixed-grid offset can fold the threshold into the master, reducing later random generation and synchronization traffic.

This establishes a close temporal-coupling comparator: reusing randomness to reduce representation changes is not itself a new idea. It differs from sharing thresholds across simultaneous tensor coordinates and from certifying the error of one current activation product.

Proposition 1 explicitly assumes that the master does not depend on its threshold. Section 3.3 acknowledges that training violates this independence and checks empirical predictions instead. Consequently, its fixed-input marginal result does not justify conditional unbiasedness when an adaptive network reuses seeds that helped create its current input. A live risk controller must state its seed/input independence or analyze the dependent law. Reported RL-training quality and synchronization improvements do not establish compute-bound inference energy or a local GEMM certificate.
