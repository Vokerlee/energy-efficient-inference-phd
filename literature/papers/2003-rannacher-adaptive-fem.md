# Adaptive Finite Element Methods for Partial Differential Equations

- Citation key: `rannacher2003adaptive`.
- Author: Rolf Rannacher.
- Version: arXiv math/0305006v1, submitted 1 May 2003.
- Source: [primary lecture](https://arxiv.org/html/math/0305006v1).
- Reading: Sections 1–3, including Propositions 1–2 and the practical
  evaluation paragraph, reviewed 12 December 2026. Later optimal-control,
  eigenvalue and flow applications were not independently audited.

## Established representation and practical distinction

The lecture develops target-specific error representations for Galerkin
approximations through a stationary Lagrangian. Proposition 1 retains a
cubic remainder; Proposition 2 expresses output error through primal and
dual residuals and approximation errors. The practical evaluation discussion
uses reconstructed primal/dual solutions and neglects that remainder.

Thus a formal error identity and its implementable estimator are distinct.
The adjoint supplies sensitivity to a chosen functional rather than only a
global state norm. The lecture prices it as a linear solve relative to the
generally nonlinear primal problem; that is not zero computation.

## Use and boundary

A proposal for claim-directed AI simulation must compare with this existing
goal-oriented apparatus. A backward sensitivity pass or residual weighting
is not itself a new general principle.

An AI execution graph does not automatically satisfy Galerkin orthogonality,
stationarity or the differentiability needed by the representation. A control
threshold can add a discontinuity; a small numerical state error does not
justify discarding its effect. Paid reference residuals, dual acquisition,
finite arithmetic and justified remainder bounds remain explicit obligations.
