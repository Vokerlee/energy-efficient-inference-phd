# Optimization-Based Mappers and Lower Bounds for Tensor Problems

- Citation key: `dinh2023mappers`.
- Grace Dinh. PhD dissertation, University of California, Berkeley, 2023.
- [Institutional record](https://escholarship.org/uc/item/1jk021n0);
  [primary PDF](https://escholarship.org/content/qt1jk021n0/qt1jk021n0.pdf).
- Reviewed 13 December 2026: abstract, contents, Section 2.2.1.2 and
  Section 4.3. Chapter 3/4 full lower-bound proofs, Chapter 5/6 methods
  and experiments were not audited or reproduced.

## Existing program and numerical boundary

The dissertation connects tensor communication bounds, attaining tilings and
architecture-informed mapping optimization. The inspected scheduling discussion
explicitly explains how storing partial sums at lower precision restricts legal
loop orders. The convolution application uses different operand/output widths
and modifies mapping constraints for shared arguments and a separate accumulator.

Neither general tensor mapping nor precision-aware buffer constraints are a
new apparatus by themselves. This source also prevents claiming that numerical
storage restrictions were universally ignored in earlier mapping work.
The inspected examples do not establish preservation of every intermediate
rounding in a specified reference recurrence. That question needs a particular
reference and evidence beyond absence of a phrase in these sections.
Use alongside the related convolution paper; their overlapping application
is not independent experimental confirmation. No target performance transferred.
