# Approximation Metrics for Discrete and Continuous Systems

- Citation key: `girard2007approximationmetrics`.
- Antoine Girard; George J. Pappas. IEEE Transactions on Automatic
  Control52(5),782–798,2007; DOI:
  [10.1109/TAC.2007.895849](https://doi.org/10.1109/TAC.2007.895849).
- [Primary author PDF](https://georgejpappas.org/papers/J29.pdf).
- Reviewed13December2026: introduction, SectionII exact relationships,
  SectionIII regularity and SectionIV-B approximate-simulation/metric prose.
  Extracted equations omit symbols; detailed proofs, composition algorithms
  and continuous examples were not audited or reproduced.

## Apparatus and transfer boundary

The framework compares observations of transition systems rather than requiring
identical internal states. Approximation precision controls observation distance;
exact relationships appear at zero precision. Its formulation covers discrete
and continuous systems, with explicit regularity conditions for some results.

A native tensor/control machine can instantiate transition-system observations;
that alone is not a new bisimulation theory. A mode or accumulated comparison
score must be included in the observed object if the claim depends on it.
Current tensor proximity does not automatically bound such an observation.

Finite-reference construction, efficient certificates and acquisition/service
costs require separate arguments. The inspected passages do not establish
scalability or practical savings for AI simulation; conversely their broad
expressiveness cannot be dismissed because their examples are continuous.
