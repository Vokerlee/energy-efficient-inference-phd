# Tight Bounds for Low Dimensional Star Stencils in the Parallel External Memory Model

- Citation key: `hupp2012star`.
- Philipp Hupp and Riko Jacob. Preprint (2012).
- [Reviewed version](https://arxiv.org/abs/1205.0606v3).
- Reading scope: Abstract and §§1.1.1–1.1.2 on pp. 5–7, including the evaluation rule.

## When a geometric bound prices input words

The model counts transfers for low dimensional star stencils.
A point is evaluated with its required neighbors in internal memory.
This supplies a concrete premise for converting a spatial boundary
into input obligations. A star uses Manhattan distance, whereas a
square convolution also reaches the corners.

For a fused or coded implementation, entire input words need not
coexist. Prove what the final output can still distinguish, even
if all visited sites have already contributed to partial sums, before
charging them to a memory budget.
