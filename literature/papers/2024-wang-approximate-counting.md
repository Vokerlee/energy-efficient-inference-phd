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

## Parallel inputs and terminal accuracy

The [preprint](https://arxiv.org/pdf/2406.12149) defines the layered
program and parallel input contract in Definitions 3.1 and 3.4.
Each step supplies a binary vector. The terminal vertex must report
one real estimate per coordinate. At additive error $n/3$, Theorem
5.1 gives a lower bound with exponent proportional to the number of
coordinates. Open Problem 5.7 asks whether the full exponent is
necessary, explicitly discussing fixed dimension. The two claims are
different. An upper bound below the proposed exponent can coexist
with the theorem.

The distinction for streaming a tensor is whether a controller can
ignore some positions and retain only a rounded partial count. That
depends on the allowed error and on whether the output is due at the
end or after every prefix. The added reading covers the definitions,
Theorem 1.7 and the discussion of Open Problem 5.7 in the preprint.
It makes no claim about later resolutions or the conference text.
