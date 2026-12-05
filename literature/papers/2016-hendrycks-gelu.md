# Gaussian Error Linear Units (GELUs)

- Citation key: `hendrycks2016gelu`.
- Authors: Dan Hendrycks; Kevin Gimpel.
- Version: arXiv:1606.08415v5, revised 2023-06-06; original submission 2016.
- Source: [primary text](https://arxiv.org/html/1606.08415v5).
- Reviewed: 2026-12-05. Status: **full-text focused reading**.
- Reading focus: Section 2: exact formulation and stated approximations.

## Mechanism and comparison boundary

Defines GELU as x times the standard normal cumulative distribution function.
Also gives tanh and scaled-sigmoid approximations, explicitly separating them
from the exact formula.

The definition supports analytical source-range reasoning without activation
calibration. A lower bound for the ideal function is not automatically a bound
for a finite-precision approximation or a later residual/gated product. Any
bound used to select an encoded format needs a declared producer contract and
rounding domain. The paper does not establish a packed-source energy saving or
our runtime-storage policy; those require separate verification.
