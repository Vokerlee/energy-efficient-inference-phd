# Inapproximability of Treewidth, One-Shot Pebbling, and Related Layout Problems

- Citation key: `wu2014layout`.
- Yu Wu, Per Austrin, Toniann Pitassi and David Liu. JAIR 49, 569–600 (2014).
- [Journal](https://doi.org/10.1613/jair.4030) · [Author copy](https://www.cs.utoronto.ca/~toni/Papers/treewidth.pdf#page=12).
- Reading scope: Sections 2.3–2.4, layout definitions and Table 1. The hardness proofs were outside this comparison.

## What carries over

Counting vertices on the processed side that still have a neighbor across the cut gives a classical layout objective. Undirected layouts allow free order. A dependency DAG instead restricts the orders available for execution.

In the [retention derivation](../../notes/core/graph-release-and-the-price-of-retention.tex), the waiting graph relates **positions** through their vector contributions. Its cycles are compatible with an acyclic computation. Mapping its boundary to two alternative numerical states requires an additional argument.
