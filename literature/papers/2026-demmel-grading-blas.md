# How to grade the accuracy of the BLAS

- Citation key: `demmel2026gradingblas`.
- Authors: James Demmel; Greg Henry; Igor Kozachenko; Julien Langou; Xiaoye Sherry Li; Jason Riedy; Jackson Vanover.
- Reviewed version: arXiv:2609.12307v1.
- Source: [primary text](https://arxiv.org/html/2609.12307v1).
- Reviewed: 2026-12-12, focused Introduction, grading definitions and Section 11; unreproduced.

## Mechanism and comparison boundary

Distinguishes componentwise, range-based and normwise matrix-product error
grades. Describes input-range-based hybrid emulation with accurate fallback.
An accuracy contract and its test design must be explicit; agreement with
one library does not automatically identify the implemented arithmetic.

Useful for simulator references, integer emulation and adaptive dispatch.
Input-dependent safe emulation is already deployed precedent, not a new
idea supplied by our project. A grade is not bitwise agreement with a chosen
ordered device computation or an end-to-end neural accuracy guarantee.
No test suite, library implementation or reported performance was reproduced.
