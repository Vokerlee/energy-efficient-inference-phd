# Arithmetic Complexity of Computations

- Citation key `winograd1980arithmetic`.
- Shmuel Winograd. SIAM CBMS-NSF Regional Conference Series in Applied Mathematics, 1980.
- Source [SIAM monograph and chapter excerpts](https://doi.org/10.1137/1.9781611970364).
- Reviewed 2026-12-17. Publisher overview and relevant chapter excerpts reviewed.

## Scope

The monograph studies arithmetic operation counts for computing systems of
bilinear forms. Chapters 4 and 5 develop polynomial products and finite
impulse response filters. Chapters 6 and 7 examine modular polynomial
products, cyclic convolution, and Fourier transforms.

## Use in convolution comparisons

The arithmetic model defines convolution and filtering baselines that can
be compared with the matrix operations of an accelerator. To transfer an
algebraic construction to a low-precision matrix path, account separately for
the representable coefficients, transform operations, packed array issues,
partial sums, and data movement.
