# The object being studied

[Research map](README.md) · [Results](results.md) · [Limits](limitations.md)

## From a graph to a decision

Fix a computation graph, a legal execution order, a reference execution,
a candidate and an output discrepancy. Unroll repeated steps over a fixed
horizon. Keep all uses of a shared tensor consistent. The graph can include
matrix products, convolutions, vector operations, nonlinearities and branches.
A cut is a point in the schedule at which some input has arrived and some
may still be unavailable.

Consider a cheaper matrix product followed by a residual addition and
normalization. A measurement of the product error can omit its direction.
[Error direction](../notes/supporting/activation-error-direction.pdf) explains
why even a fixed downstream linear map can distinguish equal magnitudes.
[Normalization](../notes/supporting/normalization-metric-information-20261211.pdf)
changes the relevant comparison again. Specify where the decision is evaluated
before choosing which input statistics to keep.

## Common futures

Let $h$ denote a history of available blocks and $q$ a possible continuation.
Write $D(h,q)$ for the set of legal answers. For output loss $L$, safety
limit $u$ and margin $g>0$, require acceptance for $L\le u-g$ and rejection
for $L>u$. Either answer is legal between these regions. The margin prevents
the always-reject policy from solving the whole problem whenever mandatory
acceptances exist. A different task, [safe coverage](../notes/supporting/safe-admission-coverage.pdf),
allows fallback everywhere and measures how many safe opportunities survive.

If histories share a stored state, the histories compatible with each future
must have a common legal answer for that future. Otherwise a deterministic
decoder would have to return conflicting answers from identical inputs.
This gives a direct lower-bound test. Construct a set of histories where each
pair admits a common future forcing opposite responses. Every member needs
a distinct state.

## From one cut to a stream

An implementation also needs a single next state for each reachable pair
of current state and new block. A family of labels with that property and
legal terminal answers defines a deterministic stream by induction. With
restricted operations the update must also be implementable by those
operations. See [the graph proof](../notes/core/decision-memory-across-cuts.tex)
and [the observation model](../notes/core/observation-work-and-bits.tex).

Count retained codes, flags, temporary copies surviving the cut and side
information. Declare public parameters and reread rights explicitly.
The unrestricted state model leaves within-update work and workspace free.
A schedule comparison must price them separately.

## Established foundations

[Decision-relative information](../literature/papers/1953-blackwell-comparison-experiments.md),
[transition closure](../literature/papers/1993-kam-exact-state-minimization.md)
and [relaxed verification](../literature/papers/1992-novak-relaxed-verification.md)
supply distinct parts of this formulation. The [specific bounds](results.md)
need additional geometric or computational hypotheses. Their proofs and
their priority relative to prior work are separate questions.
