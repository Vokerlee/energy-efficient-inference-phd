# The Complexity of Finite-Valued CSPs

- Johan Thapper and Stanislav Živný; Journal of the ACM 63(4), Article 37 (2016).
- [DOI](https://doi.org/10.1145/2974019),
  [Oxford journal metadata](https://ora.ox.ac.uk/objects/uuid%3A9030708d-1cf0-435f-80ad-d591addd1668).
- [Primary v4](https://arxiv.org/pdf/1210.2987v4), 21 September 2016.
- Reviewed 2026-12-13: Definition 1 and Theorem 6 statement/opening proof.
  Core/polymorphism proof dependencies and algorithms not independently audited.

## Existing general apparatus

A VCSP minimises a weighted sum of cost functions from a fixed finite-domain
language. The main classification separates languages solved by basic linear
programming from an NP-hard case, with a Max-Cut hardness condition and an
algebraic tractability criterion.

## Research boundary

A numerical tractability result is not a new general CSP dichotomy. Its
specific arithmetic reduction still needs proof. Interval-only source domains
and nonnegative failure weights must be preserved: arbitrary unary prices or
noninterval preferred sets enlarge the problem class. A classification of an
unrestricted language cannot silently establish a claim for a differently
restricted instance family. Compare the
[native filtering baseline](2016-bagnara-maximum-ulp-filtering.md).
