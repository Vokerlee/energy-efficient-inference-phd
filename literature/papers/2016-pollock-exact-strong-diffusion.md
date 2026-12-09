# On the exact and epsilon-strong simulation of (jump) diffusions

- Citation key: `pollock2016exactstrong`.
- Authors: Murray Pollock; Adam M. Johansen; Gareth O. Roberts.
- Version: Bernoulli22(2):794–856,2016; DOI10.3150/14-BEJ676.
- Source: [primary text](https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/johansen/publications/PJR16.pdf).
- Reviewed: 2026-12-09. Focused primary reading of Section5.2 Algorithm10 and Section6 Theorem2, Corollary2, Algorithm11 and Eq46; full63-page theory and implementations not audited.

## Mechanism and comparison boundary

Refines lower/upper probability bounds until one uniform random number lies
outside their unresolved interval. Almost-sure termination under convergence
and finite expected refinement cost are separate requirements. Equation46
expresses expected iterations through the remaining interval widths.

This establishes retrospective bound-based random decisions; adding a numerical
precision ladder to such a test is not a new general principle. Algorithm10
also chooses path intervals to refine, while its discussion reports practical
cost problems from slowly converging bounds.

The setting is exact/epsilon-strong simulation of Brownian and jump diffusions,
not quantized neural denoisers or finite hardware arithmetic. Transfer requires
valid bounds on the actual decision probability, all refinement/replay work,
and the intended observable law. It does not provide those neural bounds or
certify a low-cost accelerator observer. No implementation result reproduced.
