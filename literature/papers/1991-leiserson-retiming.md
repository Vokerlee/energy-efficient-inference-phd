# Retiming Synchronous Circuitry

- Citation key: `leiserson1991retiming`.
- Charles E. Leiserson and James B. Saxe. Algorithmica 6, 5–35 (1991).
- [Primary text](https://www.cs.columbia.edu/~CS6861/handouts/leiserson-algorithmica-88.pdf).
- Reading scope: abstract, state minimization with breadth costs and the discussion of shared fanout around Figures 5 and 6, pp. 26–29.

## When different consumers can share one record

Integer changes in position affect storage on adjacent edges through
differences of vertex labels. The cost can depend on width. If a
common signal has several destinations, the maximum required register
depth can account for storage shared by the branches. Counting all
edges separately would miss that saving.

The same mathematical structure occurs when moving a strip boundary
through a graph with a common spatial grid. Edge radii impose precedence.
The shared interval of earlier columns needed later depends on the
furthest consumer. This correspondence does not establish that the
same representation answers all consumers or that changing the order
of spatial delivery is free. Prove these two conditions separately.
