# Minimum Cuts and Maximum Flow in Planar Graphs

- Citation key: `erickson2023planarcuts`.
- Jeff Erickson, computational topology course notes, 2023.
  [Minimum Cuts](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/16-minimum-cut.html)
  and [Maximum Flow](https://jeffe.cs.illinois.edu/teaching/comptop/2023/notes/18-maximum-flow.html).
- Reading scope: planar bond and simple-cycle duality, directed capacities
  and residual path formulations. These are expository references.

## Counting obstructions rather than schedules

A minimal separating edge set in the underlying plane graph has
a simple dual cycle. With an additional outer edge between the
terminals, that cycle must cross the added edge. In a bounded-face
grid this permits counting short separating contours without
enumerating all vertex subsets.

Directed capacity prices only forward crossings, although the
cycle also contains backward crossings. A separate length argument
is needed before using a contour count to bound probabilities.
The planar result alone implies no property of numerical activations.
