# On Computing Functions with Uncertainty

- Citation key: `khanna2001uncertainty`.
- Authors: Sanjeev Khanna; Wang-Chiew Tan.
- PODS 2001, pages 171–182; DOI `10.1145/375551.375577`.
- [Primary proceedings PDF hosted at Princeton](https://www.cs.princeton.edu/courses/archive/spr04/cos598B/bib/KhannaT.pdf).
- Reviewed 14 December 2026: abstract, Introduction and Section 2 definitions.
  Later algorithms, competitive proofs and appendix not audited or reproduced.

## Existing apparatus and transfer limits

Unknown values lie in supplied intervals; an adaptive probe reveals a value at
its specified cost. Computation must satisfy the requested precision for every
remaining completion. The paper treats selection, sum/average and compositions,
with several precision models and potentially unequal probe costs. Its
preliminaries restrict interval values and costs to be nonnegative.

Thus bounded-error adaptive observation and function composition are prior art.
A tensor application must construct sound observations from its actual finite
arithmetic, identify which queries are realizable before commitment, and charge
incremental observation, retention and execution service. Those obligations do
not establish that an entirely new generic query framework is necessary.
