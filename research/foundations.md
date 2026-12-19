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

## From an output contract to a memory prediction

There are three different questions about the same graph.

1. **Can two histories share a label?** A common legal continuation that
   forces opposite decisions separates them. An answer available only
   by changing an earlier tensor is inadmissible as a witness.
2. **Can the label survive the next update?** For each next symbol there
   must be a common successor for histories that admit it. Under a known
   schedule each distinct attainable label counts toward peak state.
3. **Which distinctions can share a counter?** A component of the past
   that translates an active sum may fit in its initial value. An effect
   that changes a slope or the response to a later branch may require
   its own representation. Both the reachable set and the tolerance matter.

### Align the tolerance conventions

The safety rule above and a symmetric sign test have different endpoint
conventions. Put $F_g=L-u+g/2$ and let $S(F_g,\gamma)$ require acceptance
at $F_g\le-\gamma$ and rejection at $F_g\ge\gamma$. Then

$$
S(F_g,g)\le S_{\rm safety}(u,g)\le S(F_g,g/2).
$$

The first test forces a subset of the safety obligations. The second
also forces rejection at $L=u$, where safety allows either answer.
At fixed $g$ this gives two usable comparisons. If $g$ shrinks, the
score itself moves. Check that the proof constants are uniform and
that both margins lie in range before transferring an asymptotic law.

### Separate length from precision

The [fixed-horizon graph result](../notes/core/decision-memory-across-cuts.tex)
uses independent boundary derivatives to count distinctions at accuracy
$\gamma$. Its constants can depend on the horizon. For a growing number
$N$ of updates per phase, use [the streaming version](results.md#moving-decision-boundaries)
when the input grid and phase assumptions hold. On one regular patch
$k$ active directions and $r$ past parameters can force at least

$$
k\log_2 N + r\log_2(1/\gamma)-O(1)
$$

bits. The extra cost of an active direction over a stored parameter
comes from repeated updates. To prove equality construct a representation
on **every legal input** with a bounded offset for the active counters
and enough additional labels for the remaining response. At a different
phase another pair of dimensions may dominate. At vanishing slopes
[disjoint scales](results.md#quadratic-decisions) can add bits missed by
a calculation at one regular point.

### Checks that distinguish the assumptions

| Change just this condition | Consequence and scope |
|---|---|
| Couple rows with unchanged marginal ranges | The [joint alphabet](results.md#decision-directions) can lose an independent direction. Splitting a duplicated activation into independent inputs changes the problem. |
| Finish a gate before reading its coefficients | The [conditional dimension](results.md#conditional-order) can drop. In the zero-score example an arbitrary prefix representative can lose a forced sign. Only the open sign regions in the proof justify the update. |
| Return to every group more frequently | The [cyclic bound](results.md#cyclic-reductions) needs enough fresh visits to build the common count paths. A single completed gate can have a different exponent. |
| Shrink the margin as visits grow | [Uniform separation](results.md#resolution-between-visits) uses legal zero completions and queries that expose the whole mean. A single comparator may expose only the residual response. |
| Keep cut ranks fixed and move an additive input | In [one quadratic graph](results.md#quadratic-decisions) the power of inverse margin changes. A shift absorbs a past contribution only while future responses permit it. |
| Share a denominator across two outputs | The [comparison of normalized coordinates](results.md#moving-decision-boundaries) reduces to the sign of a difference. Keeping one normalized coordinate for an independent comparison requires additional parameters. |
| Increase the terminal error allowance | The [parallel-count construction](results.md#parallel-counts) can share exact counting time across input coordinates. A small-margin lower bound need not apply. |

These are analytic checks within specified families. A finite separation
with constants appears in the [shifted inner product](results.md#finite-product-bounds).
Neither favorable ordering nor a compressed label establishes feasible
transition work, timing or improvement at equal network quality.

## Established foundations

[Decision-relative information](../literature/papers/1953-blackwell-comparison-experiments.md),
[transition closure](../literature/papers/1993-kam-exact-state-minimization.md)
and [relaxed verification](../literature/papers/1992-novak-relaxed-verification.md)
supply distinct parts of this formulation. The [specific bounds](results.md)
need additional geometric or computational hypotheses. Their proofs and
their priority relative to prior work are separate questions.

[Common suffixes for attention](../literature/papers/2026-he-finite-horizon-observability.md)
already connect observability and horizon. [Deterministic counting](../literature/papers/2024-wang-approximate-counting.md)
already tracks uncertainty through many updates. [Algebraic branching
programs](../literature/papers/2025-ramya-roabp-order.md) already relate
variable order to cut ranks. The questions to check for overlap are the
joint dependence on length and precision, the extra factor near a vanishing
slope, the matching nonlinear examples and the terminal counter schedule.
The general ideas of observability, counting and layout rank alone do not
establish priority for any of these results.
