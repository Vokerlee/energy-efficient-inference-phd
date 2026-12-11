# Selecting Computations: Theory and Applications

- Citation key: `hay2012computations`.
- Authors: Nicholas Hay; Stuart Russell; David Tolpin; Solomon Eyal Shimony.
- Version: UAI 2012, pages 344–353; author manuscript.
- Source: [primary text](https://people.eecs.berkeley.edu/~russell/papers/uai12-meta.pdf).
- Reading: full-text focused, Section 2, especially Definitions 1–3 and Theorems 4–5, 2026-12-10; results unreproduced.

## Mechanism and comparison boundary

Computations are costly information-gathering actions followed by a terminal decision. A metalevel MDP balances expected decision utility and computation cost; a perfect-information bound controls the optimal expected sampling effort under its assumptions.

This establishes the generic value-of-computation and stop/acquire formulation. Recasting precision selection as a Bellman equation alone is not a new contribution. Its Bayesian utility model is not a sure-safety numerical certificate, and a prior or transition model cannot be silently replaced by an empirical confidence score. Hardware buffering, observation arithmetic and finite execution semantics are not priced by its abstract constant-cost computation model.

## State and budget scope

Primary Section 2 refresh, 2026-12-12: Definition 3 already permits
state-dependent available computations. The following discussion explicitly
encodes deadlines or spent cost by augmenting state. Adding state, a stop
action or a budget therefore does not distinguish a new numerical controller.
Finite arithmetic and a concrete affordable policy still require evidence.
