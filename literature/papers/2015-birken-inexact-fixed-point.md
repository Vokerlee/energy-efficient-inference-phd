# Termination criteria for inexact fixed-point schemes

- Citation key: `birken2015inexactfixedpoint`.
- Author: Philipp Birken.
- Publication: Numerical Linear Algebra with Applications 22(4), 702–716 (2015), [DOI](https://doi.org/10.1002/nla.1982).
- Technical source: [author preprint](https://www.mathematik.uni-kassel.de/~birken/BirkenPreprintInexactFixedPoint.pdf), dated 1 October 2013, titled “Termination criteria for inexact fixed point methods”.
- Reading: preprint Sections 2.1–2.3 and discussion, 2026-12-12; final manuscript and experiments not reproduced.

## Mechanism and comparison boundary

Treats approximate map evaluations as perturbations of a contraction, including
nested solves. Persistent error gives an accuracy floor; vanishing error can
recover the unperturbed fixed point.

Inner stopping relative to the current initial linear residual differs from
stopping relative to a fixed right-hand side or an absolute tolerance. The
preprint's Theorem 3 assumes convergence of the inexact outer iteration and
bounded conditioning; it does not establish convergence for arbitrary inner
tolerances.

This is prior for coupling approximation and stopping. It supplies neither a
neural activation observer nor a finite hardware cost model. Treat nested
error envelopes as sufficient bounds; cancellation prevents inferring
componentwise necessity from those bounds. Keep the inspected preprint
separate from the final publication.
