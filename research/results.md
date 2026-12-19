# What the derivations establish

[Research map](README.md) · [Assumptions](foundations.md) · [Counterexamples](limitations.md)

These are statements from the linked derivations. Each row of the argument
has its own domain. A result about all deterministic encoders is stronger
than a result about a chosen arithmetic update. The links provide the
proofs for scrutiny. They do not certify publication priority.

## Graph

[Successive cuts](../notes/core/decision-memory-across-cuts.pdf) · [Proof](../notes/core/decision-memory-across-cuts.tex)

A valid summary must both permit a legal final answer and support each
future update. The two-cut construction makes the penalty for minimizing
the cuts independently arbitrarily large. Under additional regularity
hypotheses the same note gives simultaneous leading bounds. This distinction
motivates looking for a matrix case with an explicit causal construction.

## Observation

[Work before storage](../notes/core/observation-work-and-bits.pdf) · [Proof](../notes/core/observation-work-and-bits.tex)

Take the maximum of zero and $n$ coordinates in the continuous cube
$[-1,1]^n$, with the single fixed threshold and margin specified in the note.
Allow affine maps, nonlinear gates whose direct input rows span at most
$w<n$ dimensions, and parallel interval fields. Exactly $n-w$ stored bits
are needed in that model. A direction invisible to the gates forces enough
fields to distinguish threshold crossings. Pairwise maxima and threshold
bits attain the bound. The parameter $w$ measures rank, not hardware ticks.

## Matrix memory

[Threshold profile](../notes/core/matrix-threshold-memory-profile.pdf) · [Proof](../notes/core/matrix-threshold-memory-profile.tex)

Write a matrix result as $Ax+By$ with prefix $x$ and future $y$. Require
acceptance up to Euclidean radius $r$ and rejection above $r+g$. In the
[graph convention](foundations.md#common-futures) this sets $u=r+g$.
The radius stays fixed as $g$ shrinks. For a fixed finite order, independent
compact convex block domains containing a neighborhood of zero, arbitrary
deterministic updates and no reread, the minimum at each cut is

$$
b(g)=k\log_2(1/g)+O(1).
$$

One causal encoder attains the leading terms together. The projection of
the prefix onto the future span has dimension $\operatorname{rank}(A^\top B)$.
Its orthogonal remainder can contribute one extra length. The coefficient
also depends on reachable crossings. A constant test or an absent future
span gives zero. With a one-dimensional future, one projected dimension
and a nontrivial remainder, the second dimension counts only when both
crossings can be reached in the interior as specified in the proof.
[Finite input grids](../notes/supporting/two-resolutions-of-matrix-decisions.pdf)
require a separate analysis.

## Order

[Order and receiver](../notes/core/matrix-order-and-vector-receiver.pdf) · [Proof](../notes/core/matrix-order-and-vector-receiver.tex)

For $T$ repetitions of each of $d$ basis vectors, permute the operands
together. The exact product stays fixed. The following entries are
asymptotic **peak state counts** up to factors depending on fixed $d$.
Take the binary logarithm and round up for fixed-width bits.

| Test at radius 1/4 | Interleaved coordinates | Grouped coordinates |
|---|---|---|
| Maximum absolute coordinate | $(T^2/g)^d$ | $T^2/g$ |
| Euclidean length | $(T^2/g)^d$ | $T^2/g^2$ |

Here $d\ge2$, $T\ge8$ is divisible by four, $0<g\le1/32$ and each input
ranges independently over $[-1,1]$. Grouping lets a completed coordinate
contribute to a downstream reduction. The bound assumes the chosen order
is supplied. Reordering a live tensor can cost storage and time.

## Roundoff

[Retained directions](../notes/core/retained-directions-and-roundoff.pdf) · [Proof](../notes/core/retained-directions-and-roundoff.tex)

Fix the update that rounds retained projected coordinates to a uniform
nearest grid and keeps discarded squared length exactly. For inputs in
the Euclidean unit ball, two constructed matrix families match in the
singular values of every prefix–suffix cross block. Yet the largest safe
grid steps scale as $g/\sqrt{T}$ and $g/T$ for small margins. Alignment
across updates changes how errors combine. This comparison constrains
that update only. It leaves the optimal finite arithmetic encoder open.
