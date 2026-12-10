# Pseudorandomness — pairwise and higher independence, §3.5

- Citation key: `vadhan2012pseudorandomness`.
- Author: Salil P. Vadhan.
- Source: [author-hosted chapter](https://people.seas.harvard.edu/~salil/pseudorandomness/basic.pdf).
- Refreshed 2026-12-10: **focused primary reading**, Construction 3.23,
  Proposition 3.24 and Section 3.5.5, Construction 3.32, Proposition 3.33,
  Corollary 3.34. The complete monograph was not reviewed.

## Mechanism and limits

For uniformly and independently selected field elements a and b, the affine
family h(x) = ax + b yields pairwise-independent uniform values at distinct x.
The chapter proves this using the unique affine map through any two specified
points. The zero value of a belongs to the family.

This is an established randomness-saving construction, not a new stochastic
multiplier. Pairwise independence supports variance addition, but does not
justify concentration bounds requiring full independence. Excluding seeds or
reusing a seed across cycles changes the distribution. Finite-field evaluation
and fresh seed delivery also need hardware accounting.

Section 3.5.5 gives k-wise uniform field values by evaluating a degree-(k−1)
polynomial with independent uniform coefficients. This supplies a classical
four-wise family for fourth-moment calculations. It does not imply conditional
independence after revealing earlier outputs or reusing the seed on adaptive
network states. Finite-field evaluation and seed supply remain paid operations.
