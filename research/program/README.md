# Which hardware capabilities does a family of neural networks need?

[Current plan](PLAN.md) · [Research protocol](RESEARCH.md) · [Storage protocol](STORAGE.md) · [Ideas](IDEAS.md)

Local image and video generation places a deadline on a computation with
limited storage. A convolution can use fewer multiplications yet require
more temporary data. A smaller activation can still require the original
operand for a later reader. Designing from operation counts alone can
therefore select a device that cannot execute the intended graph on time.

**Central question.** Given a family of mixed tensor graphs,
which intermediate distinctions must remain observable for
the required outputs, and by which physical event? Derive
what state, metadata and service a device needs to preserve
them. The [receiver disclosure comparison](ARCHITECTURE.md#the-receiver-must-be-known-before-the-information-it-needs-is-selected)
is a worked case: changing when one fact becomes visible
changes the feasible checkpoint and the useful operand
message, even at equal exactness. This is a joint prediction
about information, representation and timing. A
[family certificate](METHODS.md#certifying-choices-for-the-family)
then determines which capabilities a shared device can
remove and names the legal alternatives that would refute a
proposed restriction.

## Findings to carry forward

- [Quality](SYNTHESIS.md#quality). The next reader determines which differences matter.
- [Resources](SYNTHESIS.md#resources). Check which costs survive changes of execution order.
- [Family](SYNTHESIS.md#family). Limits for one device combine graph-specific minima.

## The argument at a glance

| Layer | What it contributes | Where the argument lives |
|---|---|---|
| Motivation and scope | Which workloads, quality criterion and device limits matter? | [Application and alternatives](IDEAS.md) · [Closest prior approaches](../../literature/README.md#closest-comparisons) |
| Mathematical model | What can a future consumer distinguish in two histories? | [Joint numerical and resource continuation](COMPOSITION.md) · [Producer format guarantees](FORMAT.md) · [Proofs across numerical cuts](../../notes/core/decision-memory-across-cuts.tex) |
| Derived bounds | Which directions survive a cut? How much state does a sequential decision require? | [Matrix](../results.md#matrix-memory) · [Nonlinear graph](../results.md#moving-decision-boundaries) |
| Method | Which requirements depend on the chosen schedule? | [From a graph to a resource bound](METHODS.md#one-graph) · [Counterexamples](../limitations.md) |
| Algorithm | Which graphs preserve resource requirements across capacities? | [Selection procedure](METHODS.md#one-family) · [Tight bound](../../notes/supporting/graphs-preserving-resource-requirements.tex) |
| Architecture | Which storage, arithmetic or dispatch mechanism can be removed? | [Result-memory proposal](ARCHITECTURE.md) · [Placed schedule](SERVICE.md) · [Adaptive precision admission](ADMISSION.md) |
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
