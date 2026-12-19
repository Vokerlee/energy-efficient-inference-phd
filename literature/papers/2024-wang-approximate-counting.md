# Tight Streaming Lower Bounds for Deterministic Approximate Counting

Yichuan Wang. [Preprint, 2024](https://arxiv.org/abs/2406.12149).
[Proceedings of SODA 2025](https://doi.org/10.1137/1.9781611978322.66).

The paper studies deterministic streaming algorithms for estimating symbol
frequencies to additive accuracy. A layer of a read-once branching program
represents the possible states after the same number of observations.
The binary case in Section 2.2 labels a state by an interval of possible
counts. A potential measures the remaining uncertainty across count values.
Too few states allow uncertainty to grow as successive symbols arrive.

For numerical reductions this supplies a way to reason about many cuts
at once. Any use for a signed accumulator must specify the attainable
increments, the output contract and which common suffixes can distinguish
two candidate partial results. The number of states translates into a
fixed bit width by a ceiling of the binary logarithm.

Reading scope was the preprint abstract, the problem and model in Section 1
and the outline for binary counting in Section 2.2. The full multicounter
proof and the proceedings version were not audited.
