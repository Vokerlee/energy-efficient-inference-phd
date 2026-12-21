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

## One device

| Proposed capability | Consequence to derive before testing | How the argument can fail |
|---|---|---|
| On-the-fly precision selection | An observation arrives early enough to save a real issue or storage block. | Recovery or [the cost of observing](../applications.md#a-quantitative-rejection-test) consumes the saving. |
| Alternative convolution paths | One mapping crosses a service or capacity limit. | [Transforms, overlap or output cost](../../notes/supporting/winograd-im2col-hardware-comparison.tex) change the ordering. |
| Reused local storage | Last read precedes overwrite under every required reader. | [Another reader](../applications.md#shared-activations) extends the lifetime. |

A design recommendation requires a causal implementation, an equally
constrained static alternative, and an independent test at the stated output.
