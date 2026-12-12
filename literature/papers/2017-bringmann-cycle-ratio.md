# Improved Algorithms for Computing the Cycle of Minimum Cost-to-Time Ratio in Directed Graphs

- Citation key: `bringmann2017cycleratio`.
- Authors: Karl Bringmann; Thomas Dueholm Hansen; Sebastian Krinninger.
- ICALP 2017, LIPIcs, article 124, pages 124:1–124:16.
- DOI: 10.4230/LIPIcs.ICALP.2017.124.
- [Primary proceedings paper](https://pure.au.dk/ws/files/120542210/LIPIcs_ICALP_2017_124.pdf).
- Reviewed 13 December 2026: introduction, Section 2.2/Lemma 2 and
  Section 2.3/Definition 3/Lemmas 4–5. Later algorithms, complexity proofs
  and experimental performance not audited.

## Existing cycle and potential machinery

The paper reviews the transformation from a cycle ratio to parameterized
edge weights and negative-cycle detection. Feasible vertex potentials and
shortest paths provide the associated certificate machinery. These are
established foundations for quantitative verification, not new controller
analysis tools invented by changing the edge-weight names.

A numerical-error charge and a signed comparison-bias charge can motivate
a related graph model. Zero-charge cycles need explicit treatment before
using a ratio; graph edges must also describe jointly feasible numerical
executions. A cycle in an overapproximation is not automatically a concrete
neural counterexample. No new ratio algorithm or physical timing interpretation
is claimed.
