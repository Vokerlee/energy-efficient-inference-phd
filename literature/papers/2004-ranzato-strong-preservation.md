# Strong Preservation as Completeness in Abstract Interpretation

- Citation key: `ranzato2004strong`.
- Authors: Francesco Ranzato; Francesco Tapparo.
- Publication: ESOP 2004, LNCS 2986, 18–32; DOI 10.1007/978-3-540-24725-8_3.
- Source: [author-hosted paper](https://www.math.unipd.it/~ranzato/papers/esop04.pdf).
- Reviewed: 2026-12-14. Introduction, Section 2 definitions, Section 3 partition correspondence, and Section 5 shell construction/results; full proofs and applications not independently audited.

## Established apparatus and comparison boundary

The paper relates property-relative strong preservation to forward-complete
abstract domains. Partition abstractions are a special case; complete-shell
refinement has a fixpoint construction. Forward and backward completeness
are distinct conditions.

This is a foundation for analyzing which observations survive numerical
representations and receiving operations. Generic context-relative preservation
and refinement cannot be claimed as new. Representation bits, runtime source
acquisition and architectural service require additional models; no cost
optimality or numerical-hardware result is inferred here.
