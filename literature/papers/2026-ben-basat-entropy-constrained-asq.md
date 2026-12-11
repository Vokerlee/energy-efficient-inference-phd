# Entropy-Constrained Adaptive Stochastic Quantization

- Citation key: `benbasat2026ecasq`.
- Authors: Ran Ben Basat; Yaniv Ben-Itzhak; Michael Mitzenmacher; Shay Vargaftik.
- Version: [arXiv2608.18147v1](https://arxiv.org/abs/2608.18147v1), 10 August 2026.
- Source: [primary text](https://arxiv.org/html/2608.18147v1).
- Reviewed: 2026-12-11. Full-text focused reading of Sections 2–5 and 7, Appendix D, Appendix E.1 and Appendix F.1. Complete proofs, experiments and implementation were not audited or reproduced.

## Mechanism

ECASQ jointly considers unbiased stochastic reconstruction error and output
entropy. Its permissible alphabet can be an arbitrary supplied set, not just
the input values. A Lagrangian dynamic program and an entropy-surrogate
approximation trade objective quality against work/storage.

Multiplier search recovers supported frontier points; a hard entropy budget
need not have a supported optimal single quantizer. Two-way time-sharing is
a different contract. Do not equate its convexified guarantee with an optimal
single fixed-width hardware action.

## Comparison boundary

The evaluation counts ideal entropy plus 32 bits per active level divided by
vector length. Global framing and finite-stream redundancy are excluded.
Consequently this is not a measured packet size or decoder throughput.

Arbitrary permitted reconstruction alphabets already have prior treatment;
restricting levels to hardware-representable values alone is not a new
optimization formulation. Actual numerical operand width, integer lowering,
decoder cost, physical mode granularity and online decision latency need
separate analysis. Source MSE and ideal storage rate establish neither network
quality nor compute-bound accelerator energy. No implementation or hardware
result is claimed for our setting.
