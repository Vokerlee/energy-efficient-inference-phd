# Division by Invariant Integers using Multiplication

- Citation key: `granlund1994invariantdivision`.
- Authors: Torbjörn Granlund; Peter L. Montgomery.
- Publication: PLDI 1994, pages 61–72; DOI `10.1145/178243.178249`.
- Sources: [author-hosted manuscript](https://gmplib.org/~tege/divcnst-pldi94.pdf),
  [bibliographic metadata](https://dblp.org/rec/conf/pldi/GranlundM94.html).
- Reviewed 15 December 2026: focused abstract, Introduction and Sections 2–3
  notation/instruction premises. Later theorem retrieval failed; those proofs,
  implementation and performance were not audited or reproduced.

## Existing mechanism

Integer multiplication, shifts and corrections replace division by constants
or divisors invariant across a runtime region. The required product bits and
setup arithmetic depend on the machine interface. Remainder reconstruction
can require further multiplication and subtraction.

This is established compiler arithmetic, including runtime invariants. A live
block maximum therefore does not make reciprocal-based quantization a new
general principle.

## Transfer boundary

A finite BF16 denominator family permits separately proved small tables,
operand-width bounds and shared work across precision queries. Correct
nearest-even codes need explicit remainder/tie handling. Such a specialization
still requires comparison with these existing arithmetic methods, table
acquisition, profile squares and native conversion semantics. The paper's
processor timings do not establish accelerator latency or energy.
