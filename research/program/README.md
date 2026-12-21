# Which hardware capabilities does a family of neural networks need?

[Current plan](PLAN.md) · [Research protocol](RESEARCH.md) · [Storage protocol](STORAGE.md) · [Ideas](IDEAS.md)

Local image and video generation places a deadline on a computation with
limited storage. A convolution can use fewer multiplications yet require
more temporary data. A smaller activation can still require the original
operand for a later reader. Designing from operation counts alone can
therefore select a device that cannot execute the intended graph on time.

**Central idea.** Start with what the application must preserve. Identify
which requirements survive a change of implementation. Then ask which
capabilities a common device can relinquish across the workload family.
A common physical interface gives one way to derive such requirements
from receiver accuracy. Feasible executions and necessary conditions
then [bound the choices for the family](METHODS.md#certifying-choices-for-the-family).

## Findings to carry forward

- [Quality](SYNTHESIS.md#quality). The next reader determines which differences matter.
- [Resources](SYNTHESIS.md#resources). Check which costs survive changes of execution order.
- [Family](SYNTHESIS.md#family). Limits for one device combine graph-specific minima.

## The argument at a glance

| Layer | What it contributes | Where the argument lives |
|---|---|---|
| Motivation and scope | Which workloads, quality criterion and device limits matter? | [Application and alternatives](IDEAS.md) · [Closest prior approaches](../../literature/README.md#closest-comparisons) |
| Mathematical model | What can a future consumer distinguish in two histories? | [Graph and legal continuations](../foundations.md#common-futures) · [Proof](../../notes/core/decision-memory-across-cuts.tex) |
| Derived bounds | Which directions survive a cut? How much state does a sequential decision require? | [Matrix](../results.md#matrix-memory) · [Nonlinear graph](../results.md#moving-decision-boundaries) |
| Method | Which requirements depend on the chosen schedule? | [From a graph to a resource bound](METHODS.md#one-graph) · [Counterexamples](../limitations.md) |
| Algorithm | Which graphs preserve resource requirements across capacities? | [Selection procedure](METHODS.md#one-family) · [Tight bound](../../notes/supporting/graphs-preserving-resource-requirements.tex) |
| Architecture | Which storage, arithmetic or dispatch mechanism can be removed? | [Joint capability removal with a schedule](METHODS.md#a-packet-level-boundary-with-a-feasible-schedule) · [Archived route decision](METHODS.md#what-changes-in-an-archived-matrix-and-vector-route) |
| Evidence | Does the conclusion survive a new graph and a stronger baseline? | [Applications](../applications.md#what-the-evidence-can-support) · [Cases and provenance](../evidence.md) |

## How the pieces fit

For a fixed application contract, move from left to right. A failed
prediction points back to the earliest assumption that no longer holds.

```mermaid
flowchart TD
    G["Graph and output contract"] --> D["Distinctions required by later readers"]
    D --> P["Legal implementations and causal choices"]
    P --> S["Schedules with storage, ports and time"]
    S --> M["Minimum over legal plans per graph"]
    M --> F["Maximum across separately compiled graphs"]
    F --> A["Candidate architecture and prediction"]
    A --> E["Independent evidence"]
    E -->|wrong receiver| G
    E -->|alternative bypasses a bound| P
    E -->|unpaid work| S
```

**Read selectively.** For the live scientific gap, open the [plan](PLAN.md).
For a derivation, use the [notes](../../notes/README.md). For one empirical
test, follow a record from the [experiment guide](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/guide/README.md).
For implementation semantics, start with the [operator map](https://github.com/Vokerlee/tensor-inference-engine/blob/b25c302f04d732205f2e28c765002dba86e78749/docs/README.md).
These navigation snapshots are independent of the historical reproduction pins.
