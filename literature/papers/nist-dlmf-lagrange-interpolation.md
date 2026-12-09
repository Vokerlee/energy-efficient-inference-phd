# NIST DLMF §3.3: Interpolation

- Citation key: `nistdlmfinterpolation`.
- Authors: National Institute of Standards and Technology.
- Version: Online mathematical reference, accessed2026-12-09; release not pinned.
- Source: [primary source](https://dlmf.nist.gov/3.3).
- Reviewed: 2026-12-09. Primary §3.3(i), equations3.3.1–3.3.5: weights, partition of unity and real interpolation remainder. Other subsections not reviewed.

## Mechanism and comparison boundary

Gives Lagrange weights and the classical derivative-based interpolation
remainder for distinct nodes. The real remainder requires continuity of the
appropriate derivative on the interval spanning the nodes and evaluation point.

These are established formulas, not new prediction or error-control theorems.
A conditional derivative bound gives a conditional interpolation bound. Past
samples alone do not certify an unknown future derivative or the drift of a
quantization residual. Separate interpolation error, model mismatch and finite
arithmetic when using this reference in runtime prediction.
