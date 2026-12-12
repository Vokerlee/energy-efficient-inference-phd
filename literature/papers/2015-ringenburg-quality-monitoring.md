# Monitoring and Debugging the Quality of Results in Approximate Programs

- Citation key: `ringenburg2015quality`.
- Authors: Michael Ringenburg; Adrian Sampson; Isaac Ackerman; Luis Ceze; Dan Grossman.
- ASPLOS 2015; DOI [10.1145/2694344.2694365](https://doi.org/10.1145/2694344.2694365).
- [Primary manuscript](https://ready.cs.washington.edu/~luisceze/publications/approxdebug-asplos15.pdf).
- Reviewed 13 December 2026: abstract, Sections 5.1, 5.3 and 6.1–6.2.
  Earlier monitor algorithms and Section 7 experiments were not audited or reproduced.

## Existing monitoring and side-effect boundary

The framework distinguishes checkable properties, current/history inputs,
execution sampling and side effects. It explicitly discusses identical
unchecked effects and restricts writes to local or declared-output objects.
Its implementation uses region ownership and copy-on-write rollback for
re-execution. Offline shadow memory has a different debugging purpose.

Thus exposing controller state as an output, isolating effects and restoring
regions are prior techniques. A causal native-state certificate still needs
valid enclosures, source versions, retained histories and complete costs.
Allowing an interval for hidden state must preserve all claimed future
observations; accepting a small current output error does not establish that.
This focused reading establishes a strong comparator, not an absence theorem
about every possible extension of the framework.
