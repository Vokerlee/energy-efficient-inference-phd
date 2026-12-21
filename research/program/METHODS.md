# From a graph to an architecture decision

[Argument](README.md) · [Current gap](PLAN.md) · [Proof index](../../notes/README.md)

## One graph

Let a tensor graph have operations as vertices and tensor dependencies as
edges. Unroll repeated steps for a declared horizon. Fix the legal inputs,
quality criterion at the receiving operation, output deadlines and available
resources. A plan includes arithmetic, layout, schedule and any decisions
made during execution. Such decisions can use only information already observed.

**Information.** If the same possible continuation forces different answers
after two histories, the stored state must distinguish them. A summary
must also support the next update. See [successive cuts](../../notes/core/decision-memory-across-cuts.tex)
and [why a cheap answer can be expensive](../../notes/core/observation-work-and-bits.tex).

**Implementation.** Turn a state bound into a physical requirement only after
specifying rereads, recomputation, data movement and lifetimes. Two intermediate
values can share an address if their actual accesses allow it. See the
[in-place construction](../../notes/supporting/reuse-between-matrix-and-vector-stages.tex)
and [fallback costs](../../notes/core/precision-commitment-and-fallback-memory.tex).

**Worked counterexample.** The raw GRN schedule holds 48,384 B and needs
768 B for a destination at first issue. The resulting 49,152 B bound depends
on that dependency. At 48,960 B three early-projection traces fit in the
slower-ingress profile. This rules out simply copying the raw bound to
every plan. Equal latency and quality still require verification.
[Record and assumptions](https://github.com/Vokerlee/tensor-inference-experiments/blob/306d38d67f467ed3cc9e7c6cf94651f42cfdfab6/reports/statistics/2026-12-20-grn-relative-capacity/README.md)

## One family

For a graph $g$, let $P_g(i)$ be all eligible plans at memory capacity
index $i$. Let $b_p$ be the required transfer budget of plan $p$. Graphs
are compiled separately and run one at a time on the same device.

$$
f_g(i) = \min_{p\in P_g(i)} b_p,\qquad
F(i) = \max_{g\in\mathcal G} f_g(i).
$$

A lower bound for $f_g$ must cover every eligible plan. One feasible
plan gives an upper bound. An empty set of plans makes the capacity
infeasible. A shared decision before graph identity is known requires a
different feasibility test.

**Selection algorithm.** Assume known nonincreasing curves on $m$ capacities,
integer values in $[0,R]$ and a nonnegative integer transfer allowance $d$.

1. Start with no selected graphs and their maximum cost set to zero.
2. Find the largest capacity where the full maximum exceeds the selected maximum by more than $d$.
3. Retain a graph attaining the full maximum there. Update the selected maximum pointwise.
4. Stop when no violation remains.

The tight worst-case number retained is $\min(m,\lfloor R/(d+1)\rfloor)$.
This [bound and sharpness construction](../../notes/supporting/graphs-preserving-resource-requirements.tex)
do not compute the underlying curves. At zero allowance even two choices
per graph can require retaining every graph. The unresolved step is to
infer constraints from structure before exhaustive mapping.

## Required information with delayed readers

Fix a boundary that every eligible implementation crosses before the
reader is revealed. Let $x$ range over a finite set of reachable histories
and $q$ over continuations, with $X_q$ the histories compatible with $q$.
An implementation carries a single message $s(x)$ across the boundary.
For continuation $q$, let $r_q(x)$ include the additional observations
available by the deadline, including reads from slower memory. Let
$A_q(x)$ be the set of outputs accepted at the required accuracy. These
sets are defined at the receiver, so they can include errors introduced
by nonlinear vector stages as well as by a matrix reduction. Any data
already moved downstream before the boundary must count in the message
or in the declared observations.

**Necessary condition.** For every message value $j$, continuation $q$ and
observation $z$ with a nonempty class, require
$$
\bigcap_{\{x\in X_q:\ s(x)=j,\ r_q(x)=z\}} A_q(x)\ne\varnothing.
$$
The receiver sees the same information for all histories in the
intersection and must produce a common permissible answer. Conversely,
if the intersections hold, selecting one answer per nonempty class
defines a decoder in the abstract model. Physical sufficiency requires
that the prefix can form the message and the receiver can implement
this decoder within the allocated service, storage and time.

If each $A_q(x)$ is a singleton, join two histories by an edge when
some common continuation gives them identical observations and distinct
required outputs. Then a state encoding is valid in the abstract model
exactly when it properly colors this graph. Each color is one message
value, so the state bound is $\lceil\log_2\chi\rceil$ bits, with $\chi$
the chromatic number. For general acceptance sets, jointly incompatible
sets of histories can be larger than pairs. Use the intersection
condition in that case. The distinction follows the
[joint-compatibility argument](../../notes/core/joint-compatibility-of-receiver-responses.tex).

To rule out an architecture, the condition must cover all its legal
observations. One way to obtain a lower bound is to give the decoder
the full transcript allowed by the contract, even if a real decoder
could only read part of it. An implementation-dependent transcript
requires proof that it is recoverable from the retained message and
this larger transcript. Unrestricted refetch or recomputation can
invalidate a claimed bound.

### Joint removal of retention and reread

For a constructive case let $x=(u,v)$ be two independently variable
$m$-bit words. A reader, revealed after the state is committed, requests
one word. A single port delivers the other word before the deadline under
the declared address contract. With that port, $m$ bits suffice. Store
$u\mathbin{\oplus}v$ and recover the requested word with a vector XOR.
They are necessary because fixing the other word leaves $2^m$ requested
values with identical observations. Without that port all $2^{2m}$
histories are pairwise distinguishable. At least $2m$ bits are necessary,
and retaining both words attains the bound. The two constructions
fit a common deadline provided it covers the charged reread and XOR.
The port contract excludes a direct reread of the requested word,
early emission of either output, and a second observation channel.

Starting with $2m$ state bits and the port, either the extra $m$ bits or
the port can be removed individually. Their joint removal is infeasible.
This also holds for a family of these graphs with word lengths at most
$m$ and at least one of length $m$, since its largest member establishes
the necessity and the constructions cover every member. More generally
intersect the acceptable capability sets of the separately mapped graphs.
For a fixed finite set of capabilities whose addition preserves all
existing plans, a proposed removal set is infeasible exactly when it
contains an inclusion-minimal infeasible subset. Single-capability tests
can detect only the singleton subsets.

The word example establishes the effect under its access contract. The
open step is to derive bounds on the observations for a real mixed
matrix and vector graph. A quantized summary, a convolution lowering or
a recomputation can each alter that contract. A resource count for a
specific implementation supplies a candidate plan and cannot exclude
the other paths.

## One device

| Proposed capability | Consequence to derive before testing | How the argument can fail |
|---|---|---|
| On-the-fly precision selection | An observation arrives early enough to save a real issue or storage block. | Recovery or [the cost of observing](../applications.md#a-quantitative-rejection-test) consumes the saving. |
| Alternative convolution paths | One mapping crosses a service or capacity limit. | [Transforms, overlap or output cost](../../notes/supporting/winograd-im2col-hardware-comparison.tex) change the ordering. |
| Reused local storage | Last read precedes overwrite under every required reader. | [Another reader](../applications.md#shared-activations) extends the lifetime. |

A design recommendation requires a causal implementation, an equally
constrained static alternative, and an independent test at the stated output.
