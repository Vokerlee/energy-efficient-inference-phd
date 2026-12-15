# The Minimal k-Core Problem for Modeling k-Assemblies

- Citation key: `wood2015minimalcore`.
- Cynthia I. Wood; Illya V. Hicks. Journal of Mathematical Neuroscience5,
  Article14,2015. DOI: `10.1186/s13408-015-0027-4`.
- [Primary open-access article](https://link.springer.com/article/10.1186/s13408-015-0027-4).
- Reviewed15December2026: Section2.2 definitions and Theorem1 proof.
  Enumeration algorithms, counting-complexity claims and experiments were
  not audited.

## Objective and quantifier boundary

The paper studies small persistent structures in a graph model of cell
assemblies. Its core definition in Section2.2 omits the usual maximality
requirement. This distinction matters when comparing a largest core with
an inclusion-minimal or minimum-cardinality subgraph.

Theorem1 connects size-k+1 core containment to clique detection. That
restriction supports a variable-threshold comparison; by itself it does not
establish hardness for a fixed k, since a fixed-size clique can be enumerated
in polynomial time. No stronger fixed-threshold result is inferred here.

This is an established comparator for coupled-action selection. Importing
its graph conclusion into numerical precision choices requires an explicit
receiver realization and matching feasible-set semantics.
