# Offering a Precision-Performance Tradeoff for Aggregation Queries over Replicated Data

- Citation key: `olston2000trapp`.
- Authors: Chris Olston; Jennifer Widom.
- VLDB 2000, pages 144–155.
- [Primary proceedings PDF](https://www.vldb.org/conf/2000/P144.pdf).
- Reviewed 14 December 2026: abstract and Introduction Sections 1.1–1.3.
  Later optimization algorithms and experiments not audited or reproduced.

## Existing apparatus and transfer limits

TRAPP retains ranges guaranteed to contain current source values. Queries
specify an acceptable answer-range width. Cached bounds and refreshed exact
values can be combined to meet that constraint; sources must maintain the
validity of retained ranges.

Thus retaining partial information and paying for selected refinements to
satisfy an accuracy request are established. A bound on stale-data uncertainty
is distinct from a certificate of finite-arithmetic conversion error. Reusing
metadata across changed tensor values, views or transforms requires a sound
update contract. Refresh cost also differs from the incremental cost of logic
fused into an operand read already required for execution.
