# Mixed-Precision in adaptive Runge-Kutta method for large ODE systems

- Citation key: `alsayed2026adaptiverk`.
- Authors: Mouhamad Al-Sayed Ali; Samuel Bernard; Arsène Marzorati; Jonathan Rouzaud-Cornabas.
- Version: arXiv2605.23727v1,22May2026; submitted preprint, not an accepted-journal claim.
- Source: [primary source](https://arxiv.org/html/2605.23727v1).
- Reviewed: 2026-12-09. Primary Sections2.2–2.5, Butcher/precision tables and accuracy definitions. Reported solver experiments not reproduced.

## Mechanism and comparison boundary

Uses an embedded Bogacki–Shampine3(2) pair with single/double arithmetic
assigned to stage components. Stage combinations and stored states remain
double precision. Acceptance uses the embedded solution difference; the study
also compares it with actual local error where an analytic solution exists.

Mixed1/Mixed2 are specified precision patterns, distinct from choosing denoiser
activation precision from current hardware observations. Performance accounting
uses an assumed low/high operation-cost ratio; safeguard casts prevent reading
it as measured accelerator throughput. Adaptive steps and mixed precision are
already combined here; the precise stage semantics and error observables must
be compared before asserting a narrower new capability.
