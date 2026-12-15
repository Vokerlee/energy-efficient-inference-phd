# Sigma Delta Quantized Networks

- Citation key: `oconnor2016sigmadelta`.
- Authors: Peter O'Connor; Max Welling.
- Publication: arXiv author version, 2016; `1611.02024v1` reviewed.
- Source: [paper](https://arxiv.org/abs/1611.02024v1); [full text](https://arxiv.org/html/1611.02024v1).
- Reviewed: 2026-11-22. Status: **full-text focused reading**.
- Reading focus: Sections 3.1–3.4, 4 and Appendix A.
- Refreshed 2026-12-15: Section 3.2, Algorithms 1–2, equation (4),
  Appendix A/equations (13)–(22). Author code and experiments not reaudited.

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
unconditional equivalence for every finite-source tie convention; this is
not a finding about the unread implementation.

State, nonlinear updates and sparse execution still cost work. Prepared scale
optimization differs from autonomous runtime policy. Operation counts do not
establish energy on a fixed-size matrix unit or diffusion quality.
