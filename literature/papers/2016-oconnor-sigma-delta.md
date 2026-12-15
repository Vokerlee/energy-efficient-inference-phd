# Sigma Delta Quantized Networks

- Citation key: `oconnor2016sigmadelta`.
- Authors: Peter O'Connor; Max Welling.
- Publication: arXiv author version, 2016; `1611.02024v1` reviewed.
- Source: [paper](https://arxiv.org/abs/1611.02024v1); [full text](https://arxiv.org/html/1611.02024v1).
- Reviewed: 2026-11-22. Status: **full-text focused reading**.
- Reading focus: Sections 3.1–3.4, 4 and Appendix A.
- Refreshed 2026-12-15: Section 3.2, Algorithms 1–2, equation (4),
  Appendix A/equations (13)–(22). Experiments not reproduced.
- Source-only inspection: author commit `473038a48b3e26903a5c649908fa8f4162fe0e5f`,
  [quantization helper](https://github.com/petered/sigma-delta/blob/473038a48b3e26903a5c649908fa8f4162fe0e5f/sigma_delta/helpers/quantization.py)
  and its sparse temporal forward caller; remaining artifact not audited.

## What it establishes

Combines temporal differences, stateful quantized emissions and accumulated
linear responses. Delta-herding relates emitted differences to a rounded
network. Scale optimization trades error against update work.

## Relevance to our goals

Foundational prior for sparse temporal updates, retained residuals and
cumulative-code implementations. These mechanisms are established.

## Limits and transfer conditions

Appendix A's proof uses a strict half-step distance condition. Transferring
the identity to an explicitly specified nearest-even implementation requires
separate treatment of exact midpoints. The inspected text does not establish
unconditional equivalence for every finite-source tie convention.

The inspected helper directly rounds cumulative sums and differences the
result. It already implements that shortcut, rather than replaying sequential
residual updates. Those are different reference contracts at finite boundaries;
this inspection does not reproduce historical package, dtype or runtime behavior.

State, nonlinear updates and sparse execution still cost work. Prepared scale
optimization differs from autonomous runtime policy. Operation counts do not
establish energy on a fixed-size matrix unit or diffusion quality.
