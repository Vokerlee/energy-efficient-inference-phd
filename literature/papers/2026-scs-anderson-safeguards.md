# SCS: Anderson acceleration and safeguards

- Citation key: `scs2026anderson`.
- Organization: SCS project.
- Type: [official documentation](https://www.cvxgrp.org/scs/algorithm/acceleration.html), accessed 2026-12-12.
- Version boundary: rendered header identifies 3.3.2 while text references 3.4.0; this is a documentation snapshot, not a pinned executable release.
- Reading: mathematical details, regularization, coefficient guard and safeguarding; no code execution or benchmark reproduction.

## Mechanism and comparison boundary

Documents history-based Anderson updates, small least-squares systems,
regularization and rejection of unstable coefficients. A safeguard compares
the new state's evaluated fixed-point residual with the preceding residual.
Failed proposals reset acceleration history.

This establishes that guarded history reuse and residual-based acceptance are
existing implementation techniques. A linear combination of past residuals
is not, in general, the nonlinear residual at the proposed state. Evaluating
that residual can require another expensive map application.

For a structured neural map, separately account for any reused linear products,
remaining nonlinear work, retained vectors and finite error allowances. This
documentation does not establish a neural activation quantizer or target-device
energy savings. Release-specific timings are not inferred from the live page.
