# Accurate Models of NVIDIA Tensor Cores

- Citation key: `khattak2025tensorcoremodels`.
- Authors: Khattak, Faizan A.; Mikaitis, Mantas.
- Publication: arXiv preprint, 2025, version 1.
- Source: [arXiv v1](https://arxiv.org/abs/2512.07004v1).
- Reviewed: 2026-11-21. Status: **abstract and bibliographic verification only**.
- Evidence: Authors describe software models of low/mixed-precision inner products.

## Scope and relevance

The abstract identifies rounding, accumulator width and normalization points
as properties that hardware-sensitive test vectors must distinguish.
It describes models for several NVIDIA matrix-unit generations and formats.
This is a reference for numerical hardware modeling, rather than a generic
assumption that all matrix instructions follow the same arithmetic.

## Limits

Model implementation, validation results and format-specific coverage have not
been examined here. No claim about arbitrary FP32 library GEMMs or whole-network
accuracy follows from this abstract check. The original reading above describes v1.

## Explicit version refresh — 2026-12-09

[Version 4](https://arxiv.org/html/2512.07004v4), revised 2026-06-11, was read
in §§3.1–3.3, 4.1.1–4.1.2 and 4.2.1. The bibliography now pins this version;
the earlier abstract-only reading remains distinguished above.

Combines generalized probes with mismatch-driven model refinement. Section
4.1.2, footnote 3 explicitly leaves a test distinguishing early normalization
before the final addend from full denormalized accumulation. This is a narrow
observation question, not absence of arithmetic modeling. Product normalization,
alignment precision and wider intermediate formats remain separate assumptions.
Model validation is finite evidence; no code or reported benchmark was reproduced.
