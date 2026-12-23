# Fast Matrix Multiplication

- Citation key `blaeser2013fast`.
- Markus Bläser, Theory of Computing, Graduate Surveys 5, 1–60 (2013).
- [Publisher](https://doi.org/10.4086/toc.gs.2013.005) · [Full text](https://theoryofcomputing.org/articles/gs005/gs005.pdf#page=14).
- Reading scope limited to Section 4.1, Theorem 4.1 and its construction.

## What carries over

For homogeneous quadratics over an infinite field, the theorem credited
to Strassen converts multiplication and division cost into a span of
products of linear forms. This already handles a nonlinear arithmetic
program for one fixed collection of outputs. Counting the declared
multiplications in a particular convolution implementation would miss
alternative programs.

## What still needs a proof

[Shared preprocessing](../../notes/core/shared-preprocessing-and-late-scales.tex)
uses the same quadratic parts of the stored functions for every possible
continuation. Optimizing each reader separately would allow incompatible
records. The smooth real model permits a local differential proof.
A discrete quantizer and a bounded number of physical weight reads
require a separate argument. The survey is used only for the arithmetic
comparison.
