# Normalized Stability: A Cross-Level Design Metric for Early Termination in Stochastic Computing

- Citation key: `wu2021normalizedstability`.
- Authors: Di Wu; Ruokai Yin; Joshua San Miguel.
- Venue: ASP-DAC 2021, pp. 254–259.
- DOI: [10.1145/3394885.3431549](https://doi.org/10.1145/3394885.3431549).
- Source: [author PDF](https://jsm.ece.wisc.edu/docs/wu-aspdac2021.pdf).
- Reviewed: 2026-12-09. **Focused primary reading**, definitions, §4.2 and §5.2. Experiments not reproduced.

## Mechanism and limits

Normalized stability characterizes convergence under a specified error budget.
Flux normalized stability compares a circuit's input and output stability,
supporting component selection and termination estimates.

The neural-network demonstration profiles training examples and uses the
aggregate stability to choose a termination cycle for subsequent testing. This
is evidence for the reported profiling procedure, not a proof that every unseen
input satisfies a deterministic output-error bound.

Early stopping, error-budgeted stream lengths and cross-level convergence
analysis are established ideas. A proposed controller must specify which
information is available during execution, its observation costs, and whether
its claim concerns average behavior, probability or every admitted input.
