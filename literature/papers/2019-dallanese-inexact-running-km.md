# On the Convergence of the Inexact Running Krasnosel’skiĭ-Mann Method

- Citation key: `dallanese2019inexactkm`.
- Authors: Emiliano Dall’Anese; Andrea Simonetto; Andrey Bernstein.
- Version: arXiv1904.08469v1, 17 April 2019.
- Source: [primary text](https://arxiv.org/html/1904.08469v1).
- Reading: Sections II–III, assumptions and contraction tracking results, 2026-12-12; proofs and experiments not reproduced.

## Mechanism and comparison boundary

Analyzes approximate averaged iterations with a changing map. Finite precision
and quantization are explicit sources of evaluation error. Approximation
allowances apply uniformly on a declared invariant domain; fixed-point drift
is separately bounded.

The nonexpansive analysis controls averaged residuals. The contractive analysis
combines propagated initial error, evaluation error and target drift. Its
asymptotic denominator requires a uniform contraction gap: individual factors
below one do not imply their supremum is below one.

This is prior for joint numerical error and changing-target analysis. It does
not provide a neural precision controller, inexpensive online acquisition of
the required bounds or a hardware implementation. Do not equate an average
residual guarantee with a pointwise guarantee at a selected stopping time.
