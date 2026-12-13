# Optimal Post-Training Quantization Scales and Where to Find Them

- Citation key: `amboage2026piso`.
- Authors: Juan Amboage, Pablo Monteagudo-Lago, Ian Colbert, Giuseppe Franco and Nicholas Fraser.
- Version: arXiv2606.10890v2,16October2026; preprint.
- Source: [primary text](https://arxiv.org/html/2606.10890v2).
- Reviewed13December2026: Section3.1 equations5–9, Section3.2 and AppendixC RemarkC.1/CorollariesC.9–C.10. Full optimality/complexity proofs, code and experiments not audited.

## Existing mechanism and scope

PiSO already sorts round-to-nearest code-transition scales and sweeps intervals
while incrementally updating a calibrated layer-output reconstruction objective.
It uses a finite codebook; AppendixC specifies ties toward zero and explains
how other deterministic tie rules change endpoint ownership. The channel-wise
global result concerns scales under RTN, not arbitrary joint code/scale choices.
Section3.2 replaces joint group optimization with independent or sequential
objectives. This is offline weight PTQ with calibration, not evidence of an
implemented online activation observer.

## Research use

Generic rounding breakpoints, finite scale intervals and incremental updates
cannot be claimed as a new apparatus. A live multiplicative-envelope profile
with receiver/native-output contracts asks a different question, but changing
the application or decision timing alone does not establish novelty. Compare
the actual information, objective, tie rule, preparation and query costs.
