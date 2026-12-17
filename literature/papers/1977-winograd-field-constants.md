# Some Bilinear Forms Whose Multiplicative Complexity Depends on the Field of Constants

- Citation key `winograd1977fieldconstants`.
- Shmuel Winograd. Mathematical Systems Theory 10, 169–180, 1977.
- Sources [DOI](https://doi.org/10.1007/BF01683270) and [IBM publication record](https://research.ibm.com/publications/some-bilinear-forms-whose-multiplicative-complexity-depends-on-the-field-of-constants).
- Reviewed 2026-12-17. Publisher listings and author-affiliation abstract reviewed.

## Result

Winograd studies the bilinear forms obtained by multiplying two polynomials
modulo a third polynomial. The minimum multiplication count can depend on
how that modulus factors over the field from which the algorithm draws its
constants. The result concerns the stated polynomial product and its algebraic
assumptions.

## Use in convolution comparisons

This gives a precedent for specifying which constants a fast transform may
use before comparing arithmetic counts across number systems. A result for
the modular polynomial product cannot be transferred directly to an arbitrary
cropped convolution, fixed-point overflow rule, or matrix-array schedule.
