# QEBVerif: Quantization Error Bound Verification of Neural Networks

- Citation key: `zhang2023qebverif`.
- Authors: Yedi Zhang; Fu Song; Jun Sun.
- Publication/version: arXiv:2212.02781v2, 23 May 2023.
- Source: [primary text](https://arxiv.org/pdf/2212.02781v2).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2–3, Algorithms 1–3, Section 4 overview and Section 5 implementation paragraph; solver completeness proof and artifact not audited.

## Mechanism and comparison boundary

Analyzes differences between a network and its fully quantized
counterpart, including activation rounding and clamping. Interval or symbolic
differential reachability supplies bounds; inconclusive cases become a joint
MILP verification problem. Quantization configurations specify signedness,
total width and fractional width.

Explicit quantizer rounding and differential verification are therefore
implemented prior mechanisms. Their mathematical quantizer model must not be
silently treated as an arbitrary device reduction contract. The inspected
formulas do not establish native non-IEEE accumulation emulation or inexpensive
reference-query scheduling for competing runtime policies. Such differences
need a useful algorithm and direct comparison, not a missing-case novelty claim.
The stated soundness/completeness belongs to the modeled verification problem.
No solver result or implementation was reproduced.

## Source-domain comparison refreshed 2026-12-13

The author-hosted CAV text, Section2.2 definitions/example and Section3.1 overview,
explicitly uses a discrete integer input region and joint difference verification.
Discrete-source semantics itself is therefore prior. A finite floating source
format and an adaptive resource-plan objective need an additional model; they
are not a replacement for the existing verification apparatus. No new solver
execution or completeness-proof audit was performed.
