# A Practical Strategy of an Efficient and Sparse FWL Implementation of LTI Filters

- Citation key: `feng2009sparsefwl`.
- Authors: Yu Feng; Philippe Chevrel; Thibault Hilaire.
- Publication: European Control Conference2009,1383–1388; author publication index verifies venue/pages.
- Source: [author PDF](https://www.docmatic.fr/wp-content/papercite-data/pdf/feng09a.pdf).
- Reviewed: 2026-12-13. Focused Introduction, SectionII.A–B, SectionIII scaling definitions and conclusion; modal construction proofs and examples not independently audited.

## Existing apparatus

The specialized implicit form records intermediate variables and the ordered arithmetic implementation. Equivalent real state-space descriptions can have different finite-word behavior. The paper jointly considers sparsity, coefficient sensitivity, roundoff and dynamic-range scaling, building on an earlier unifying framework.

A general description combining representation, precision and operation count is therefore not new merely because it is applied to numerical runtime state. Intermediate rounding boundaries must remain explicit rather than disappearing in an algebraic simplification.

## Comparison boundary

The stated sensitivity/scaling criteria concern LTI filter implementations. They do not directly prove a per-query worst-case BF16 certificate, nonlinear tensor-family closure or a finite matrix-instruction service bound. Conversely, naming those targets does not establish a new apparatus without new deductions. No filter implementation or target-hardware performance was reproduced.
