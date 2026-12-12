# Linearization Errors in Discrete Goal-Oriented Error Estimation

- Citation key: `granzow2023linearization`.
- Authors: Brian N. Granzow; D. Thomas Seidl; Stephen D. Bond.
- Related publication DOI: [10.1016/j.cma.2023.116364](https://doi.org/10.1016/j.cma.2023.116364).
- Inspected version: [arXiv2305.15285v2](https://arxiv.org/html/2305.15285v2),
  19 July 2023; reviewed 12 December 2026.
- Reading: Sections 2.3–3.2 and Section 4 verification paragraph.
  Mesh algorithms, numerical results and implementation were not reproduced.

## Mechanism and information requirements

The paper separates residual and output-functional linearization errors in
a two-level discrete adjoint estimate. Its modified representation accounts
for those errors and can use a midpoint for quadratic outputs. Cancellation
can make a neglected higher-order contribution important relative to the
retained first-order estimate.

The exact two-level representation uses the coarse/fine solution difference;
its required information is not supplied merely by the approximate coarse
solution. The paper also distinguishes that two-level error from the
remaining discrepancy to the continuous solution. The verification discussion
uses computable primal data to check an adjoint implementation.

## Use and boundary

Do not treat a first-order influence score as a certified bound, or describe
“include nonlinear terms” as a new general method. Equally, a formal exact
representation is not a cheap observer if it needs the expensive reference
state it is meant to avoid.

The inspected variational setting does not establish a bound for threshold
changes in a finite-arithmetic controller. Those require declared branch
semantics and causal continuation analysis. This is an application boundary,
not evidence that the broader error-estimation literature lacks such work.
