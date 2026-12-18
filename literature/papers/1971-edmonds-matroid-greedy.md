# Matroids and the greedy algorithm

- Citation key: `edmonds1971matroids`.
- Jack Edmonds, *Mathematical Programming* 1, 127–136, 1971.
- Sources: [DOI](https://doi.org/10.1007/BF01584082) and
  [primary paper scan](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Edmonds1971.pdf).
- Reviewed 18 December 2026: greedy optimality for weighted
  independent sets and the transversal assignment application.

## Established result and use

For a matroid with known element weights, processing candidates by
decreasing weight and retaining an element whenever independence
is preserved gives a maximum-weight independent set for
nonnegative weights. The paper also describes the transversal
case, where feasible subsets can be assigned injectively to
compatible jobs.

This yields an exact offline control for address-observation
experiments with independent additive information gains. Each
available read phase contributes slots, and a candidate is
compatible with slots where it can be served before commitment.
A matching test gives the independence oracle. A cardinality
budget is a truncation of the same independence system.

## Transfer limits

The analysis requires additive benefits, a fixed compatibility
graph and known candidate weights. The original paper supplies
the optimization apparatus. The construction of numerical witness
families, acquisition of informative addresses and a legal online
precision policy require separate results. Shared reads that resolve
multiple hidden alternatives or overlapping error effects require a
different objective.
