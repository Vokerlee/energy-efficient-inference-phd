# Error-Controlled Mixed-Precision Cholesky Factorization with MX Microscaling Formats

- Citation key: `abdurakhmanov2026mxcholesky`.
- Publication: Abdurauf Abdurakhmanov; Theo Mary; Hatem Ltaief; David E. Keyes; Suhaib A. Fahmy. Author PDF labelled ACM TOMS 52(4), November 2026; DOI 10.1145/3857919.
- Source: [primary text](https://sfahmy.github.io/publications/2026-toms-abdurakhmanov.pdf).
- Reviewed: 2026-12-12, full-text focused reading: Section 3.1, Algorithm 1, representation/factorization distinction on page 9, and Section 3.2 execution modes; unreproduced.

## Mechanism and comparison boundary

Selects tile precision with a ladder that bounds representation rounding and
underflow, using the quantizer's actual scale map. The scan inspects entries
for candidate formats. The proved local representation bound is explicitly
separate from global factorization error.

This is close prior for data-dependent, error-controlled precision selection
without treating a floating reference as exact. Its factorization objective,
entry scans and fixed tile assignment differ from a lightweight live neural
controller. Software accuracy emulation, packed-storage accounting and native
hardware evaluation have distinct scopes. The local theorem does not supply
our final-network guarantee. Neither code, experiments nor hardware results
were reproduced.
