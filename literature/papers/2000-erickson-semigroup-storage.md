# Space-Time Tradeoffs for Emptiness Queries

- Citation key: `erickson2000semigroupstorage`.
- Author: Jeff Erickson.
- Publication: SIAM Journal on Computing29(6),1968–1996,2000; DOI10.1137/S0097539798337212.
- Primary: [author manuscript](https://jeffe.cs.illinois.edu/pubs/pdf/tradeoff.pdf).
- Reviewed:13December2026. Focused Section2.1 definitions and support/partition discussion. Geometric reductions and lower-bound proofs not audited.

## Relevant existing model

Semigroup storage retains generators that are linear forms and answers a
weighted query using selected generators. Query cost counts used generators;
correctness must hold for every assignment of weights. Integral sums require
disjoint selected supports, whereas idempotent operations permit overlap.
Counting a fixed all-one weight assignment is a weaker task and does not
automatically inherit these lower bounds.

This is relevant prior for algebraically transposing source-update sparsity
into a prepared query problem. It is not a new tensor-storage abstraction.
The inspected geometric bounds do not automatically apply to a particular
finite quantizer family. Arbitrary real coefficients also need a justified
reduction before becoming integer semigroup generators. Native floating-point
addition is nonassociative, so this algebraic model alone does not establish
bitwise execution equivalence, buffer service costs or accelerator energy.
