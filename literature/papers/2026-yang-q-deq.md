# Q-DEQ: Discrete Solving and Quantization for Deep Equilibrium Models in Time Series Forecasting under Edge Deployment Coding Constraints

- Citation key: `yang2026qdeq`.
- Authors: Ruotong Yang; Hongdong Zhu; Qi Gao; Yin Ma; Hai Wei; Kai Wen.
- Version: arXiv2609.24042v1, 21 September 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2609.24042v1).
- Reading: Sections 3.1–3.4 and Algorithm 1, 2026-12-12; unreproduced.

## Mechanism and comparison boundary

Q-DEQ selects local solver directions through an encoded QUBO. Finite-difference
responses require an additional network evaluation per direction; the default
eight directions are not a cheap scalar observer.

Fixed-point solving retains continuous precision. W8A8 fake quantization acts
in a re-forward pass after solving, with quantization-aware training. Thus
quantized direction coefficients, simulated weight/activation formats and
native low-precision matrix execution are different claims.

This is relevant to solver/representation co-design, but does not itself
provide runtime activation-precision selection throughout an approximate
iteration. Local Ising-backend execution does not establish neural-matmul
energy or throughput. Preserve those distinctions when comparing implicit
inference with finite-depth or fixed-point error contracts.
