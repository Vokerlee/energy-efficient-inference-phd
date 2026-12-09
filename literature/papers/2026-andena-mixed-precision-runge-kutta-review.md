# Reduced- and mixed-precision Runge–Kutta methods in floating-point arithmetic

- Citation key: `andena2026mixedrk`.
- Authors: Tommaso Andena; Matteo Croci.
- Version: SeMA Journal, published4June2026; DOI10.1007/s40324-026-00428-9.
- Source: [primary source](https://doi.org/10.1007/s40324-026-00428-9).
- Reviewed: 2026-12-09. Publisher abstract, metadata and visible notes only; subscription full text/proofs not accessed.

## Mechanism and comparison boundary

Reviews rounding-error effects in time integration and strategies using
compensated summation, stochastic rounding and mixed precision. The abstract
states that naïve low-precision error can grow as timesteps shrink and that
suitable mixed-precision schemes recover convergence order.

Use as a foundational survey lead, not proof that all precision/step controllers
are covered. Full hypotheses, algorithm coefficients and proofs remain unread.
In particular, arithmetic roundoff, a quantized neural right-hand side and
stability of the generated distribution are separate questions. No implementation
or reported performance was reproduced; this record must not be cited as a
full-text audit of an inference controller.
