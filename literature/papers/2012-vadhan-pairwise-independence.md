# Pseudorandomness — Basic Derandomization Techniques, §3.5

- Citation key: `vadhan2012pseudorandomness`.
- Author: Salil P. Vadhan.
- Source: [author-hosted chapter](https://people.seas.harvard.edu/~salil/pseudorandomness/basic.pdf).
- Reviewed: 2026-12-09. **Focused primary reading**, Construction 3.23, Proposition 3.24 and the higher-independence comparison. The complete monograph was not reviewed.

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
