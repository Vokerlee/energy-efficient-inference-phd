# What must survive until a decision?

[How to maintain this map](../CONTRIBUTING.md)

An accelerator receives an activation, uses it in a matrix product and
releases its storage. A later residual addition can cancel a discrepancy.
A normalization can change which part of that discrepancy matters. Could a
summary made before release tell us whether the cheaper execution is safe?

[Find notes by experiment](evidence.md) · [Foundations](foundations.md) · [Results](results.md) · [Limits](limitations.md) · [Applications](applications.md)

```mermaid
flowchart TD
    G["Output decision on a graph"] -->|restrict available operations| W["Work to observe the input"]
    G -->|specialize to a norm test| M["Memory at a matrix cut"]
    M -->|vary order and receiver| O["Peak states for a matrix family"]
    M -->|fix an update rule| R["Rounding of retained coordinates"]
    R -->|optimize over all encoders for this pair| J["Joint state and late panel choice"]
    G -->|shared sums and public choices| H["Receiver and hint timing"]
    W -.-> C["Compare feasible schedules"]
    O -.-> C
    J -.-> C
    H -->|compute the choice from the stream| T["Which comparisons must survive?"]
    H -.-> C
    T -->|vary the direction of later updates| D["Decision or exact route?"]
    T -.-> C
    D -->|supply the key early and vary the late context| Y["Can several responses share a counter?"]
    D -.-> C
    Y -->|put the sum inside a monotone function| Z["Which summary can be updated?"]
    G -->|restrict to a binary reduction| Z
    Y -.-> C
    Z -->|accumulate several coordinates| V["Decision directions on the joint support"]
    G -->|restrict the final certificate| V
    V -->|alternate groups of updates| B["Local and joint dimensions"]
    V -->|condition on completed groups| P["Order for a fixed number of phases"]
    P -.-> C
    P -->|vary the margin for one output test| F["What can share a counter?"]
    F -.-> C
    B -->|tighten the margin with separating queries| U["Resolution between visits"]
    U -.-> C
    B -.-> C
    V -.-> C
    Z -.-> C
    C --> A["Check output, lifetime, capacity and time"]
```

Solid arrows show how the question changes. The example families have
their own proofs. Dotted arrows identify quantities a schedule must
account for. No timing result follows from a state bound alone.

| If you want to understand… | Follow this path |
|---|---|
| Why equal low-bit codes can lead to different decisions | [Common futures](foundations.md#common-futures) → [lost distinctions](limitations.md) → [overlapping convolution windows](applications.md#convolution) |
| Why a one-bit answer may be expensive | [Observation work](results.md#observation) → [early eligibility](applications.md#matrix-decisions) |
| Why the same matrix product can need different storage | [Threshold geometry](results.md#matrix-memory) → [order and receiver](results.md#order) → [panel order](applications.md#panel-order) |
| How much a late choice can cost | [Fixed update](results.md#roundoff) → [optimal joint encoding](results.md#optimal-memory) → [shared activation comparison](applications.md#shared-activations) |
| Which hint to send before the choice | [Receiver and timing](results.md#public-hints) → [four-panel comparison](applications.md#panel-hints) |
| When the activation determines its own route | [Difference graph](results.md#activation-dependent-routing) → [cost of producing the hint](applications.md#activation-routing) |
| When data and comparison inputs should share a summary | [Directed margins](results.md#directed-margins) → [conditions for using the result](limitations.md) |
| When pairs agree but the group fails | [Joint compatibility](results.md#joint-compatibility) → [cycle witness](../notes/core/joint-compatibility-of-receiver-responses.pdf) |
| When a small summary cannot be updated in place | [Monotone receiver](results.md#monotone-receivers) → [ReLU and block sums](../notes/core/monotone-receivers-and-streaming-memory.pdf) |
| When ideal early information saves only a bounded number of bits | [Timing versus range](results.md#normalization-context) → [one RMSNorm coordinate](../notes/supporting/context-timing-and-normalized-reductions.pdf) |
| When keeping each row separately costs extra | [Decision directions](results.md#decision-directions) → [two rows and RMSNorm](../notes/core/shared-inputs-and-decision-directions.pdf) |
| When the number of visits to a group matters | [Cyclic reductions](results.md#cyclic-reductions) → [one versus two visits](../notes/supporting/memory-under-cyclic-reductions.pdf) |
| Which group to complete first | [Conditional dimension](results.md#conditional-order) → [proof and zero-score example](../notes/core/conditional-dimensions-and-input-order.pdf) |
| When accuracy cancels a benefit of grouping | [Resolution between visits](results.md#resolution-between-visits) → [two-group comparison](../notes/supporting/resolution-and-return-frequency.pdf) |
| How to tell which earlier inputs can share the current counter | [One residual test](results.md#one-residual-test) → [unfinished products and the additive control](../notes/supporting/memory-of-future-responses.pdf) |
| Where the argument stops | [Counterexamples and controls](limitations.md) → [three quantitative comparisons](../code/README.md) |
| What earlier work already supplies | [Foundations and closest approaches](../literature/README.md) → [paper records](../literature/README.md#paper-index) |

The [notes](../notes/README.md) contain derivations and sources. The
[experiment guide](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/comparisons.md)
connects related tests. The [manuscript](../publications/gemm-simulator-accuracy/README.md)
studies numerical differences in simulation. Agreement on that workload
alone cannot certify a new precision choice.
