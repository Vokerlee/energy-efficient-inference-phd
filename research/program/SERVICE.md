# Last-reader ordering and deadline slack

[Architecture method](METHODS.md#one-device) · [Plan](PLAN.md)

A compiler can change where operands land without changing their
arithmetic. It can reuse a source slot once all its readers have
captured the operand. The alternative removes a copy or shrinks a
buffer only if its new port and overwrite constraints preserve the
receiver deadlines. This test connects the graph to both conditions.

## Representing a physical allocation

Fix one instruction and resource order, including bank admissions
and result service. Represent start and finish events by vertices.
For every precedence edge $u\to v$ with minimum delay $d_{uv}$
require $t_v\ge t_u+d_{uv}$. Charge read, write, transform, matrix,
vector and drain service on their actual resources. Represent each
port's fixed operation order by edges from a completion to the next
admission. Fixed-clock releases are constraints from a common time
origin. Add an edge from every old reader's capture to the new write
of its slot. A complete placement must include these edges or an
equivalent ownership check for every aliased allocation. The captured
state and the directed copy, if any, need their own lifetimes and slots.
A cycle with positive total delay makes the constraints infeasible.
For an acyclic event graph, its longest-path times give the earliest
schedule satisfying these declared constraints.

The placement and resource order are part of the proof. A time
calculation that accepts a high-water mark without accounting for
the simultaneously occupied addresses does not establish a feasible
layout. Port orders can include intentional idle slots required by
the operating policy. Service that breaks an assumed order, changes
a deadline, introduces additional readers or reallocates a hidden
buffer requires a new graph.

## Pricing an extra operation on a fixed order

For protected event $o$ with deadline $D_o$, let $\ell(p)$ be the sum
of baseline delays on a path $p$ from the time origin to $o$. Suppose
fixed additional service contributes $\delta_e\ge0$ to its assigned
edges, without changing the order or allocations. The same schedule
constraints still have a solution by every deadline exactly when
$$
\sum_{e\in p}\delta_e\le D_o-\ell(p)
$$
for every path to every protected endpoint. The earliest feasible
times follow by recomputing the longest paths. Checking only one
original critical path can miss a newly critical branch. A uniform
increase on every edge of a known subset can be screened by the
minimum available path slack divided by the number of affected edges
on that path, taken over paths with at least one affected edge.
The resulting bound is sufficient for all smaller edge delays.

When considering ring depth, build the overwrite constraints using
the chosen depth and address assignment. Producer backpressure can be
enforced by a credit returned after the last capture. Under a fixed
port order, the extra edges may delay ready writes and shift traffic.
The graph can certify which depths and charged service times meet
the declared endpoints. It cannot certify optimality across other
bank layouts or dispatcher orders. If a smaller depth delays the host
producer, count its retained bytes using the [producer-queue
rule](METHODS.md#when-pacing-moves-storage-to-the-producer).

## Result for a connected LTX decoder

The [archived LTX pair](https://github.com/Vokerlee/tensor-inference-experiments/blob/6af2989f75017b753dd5b824d0878bdeebcff76d/reports/statistics/2026-12-20-ltx-direct-ring-capture/README.md)
uses direct ring capture for the K256 preparer across an exact
consumer path with fixed transform and arithmetic order. It retains
the full 2 MiB result arena and includes the preparer's 18,432 B
group, cold weights and intermediate materialization. At recorded
resolution 256, the 2 MiB ordinary control sets deadlines 422,728
and 841,360 model ticks. At 1.25 MiB, the 288-row direct route
finishes at 422,680 and 841,264. This saves 768 KiB of configured
argument arena relative to that control and leaves endpoint delay
margins of 48 and 96 ticks. The 512-row direct control also reaches
both deadlines, with margins of 12 and 24 ticks. Its success shows
that direct capture is needed to interpret the main saving:
changing ring depth is not the only enabling difference. A redesigned
direct path adding at most 48 and 96 ticks of propagated delay at
the respective endpoints of the 288-row schedule stays inside its
time envelope, provided the allocations and port order remain valid.
Those margins are on output delays, not free extra port operations.

At resolution 128 the 1.25 MiB direct plan misses both original
deadlines. The archive has a direct plan meeting both at 1.75 MiB.
A device intended for both captures cannot infer a sufficient
1.25 MiB cap from the resolution-256 schedule. This is an upper
bound on a feasible configuration within the tested menu and
deadlines. It is not a lower bound against all possible 1.25 MiB
implementations of the smaller shape.

The [SANA feedback replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
illustrates the role of paid service at a different graph boundary.
Free conversion permits a smaller reservation in one service order.
Paid conversion on the shared vector path misses protected deadlines,
and half-width accuracy for that projection is not established.
Thus a defensible circuit or ISA proposal needs both a placed credit
or commit event and a bounded cost on the affected paths. These
archives support restrictions on their service models. Timing and the
availability of producer backpressure in a deployed device remain open.
