# Multi-dimensional Approximate Counting

Dingyu Wang. [Preprint](https://arxiv.org/abs/2411.03071).

Each stream element increments a single coordinate. The abstract
compares relative mean squared error for each count with a bound on
the expected squared norm of the whole error relative to the squared
norm of the vector. The second criterion permits a different tradeoff
among coordinates.

This model provides a useful check on comparisons with deterministic
parallel counting. The latter receives all coordinates at each step
and can require a worst-case additive guarantee simultaneously on
each output. The same dimension and stream length leave both the
input alphabet and the error contract unspecified.

Reading scope was the abstract only. No proof or optimality result
from this paper is used in the deterministic analysis.
