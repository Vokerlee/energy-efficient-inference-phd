# What does it cost to support a family of graphs?

**Series.** [Family](../SERIES.md#family)

**Status.** Working dissertation concept with a conditional construction.
The cost decomposition follows from the definitions. The construction below
has an elementary proof. Its priority and practical reach remain open.

**Basis.** [Inverse design](../IDEAS.md), the
[inner and outer tests](../METHODS.md#certifying-choices-for-the-family),
[graph-specific compilation](../history/V2.md#v2-002) and
[representative graphs](../../../notes/supporting/graphs-preserving-resource-requirements.tex).
The last result preserves a whole resource curve given the curves of the
individual graphs. Here the objective is one design budget. We ask when
different feasible designs can be reconciled at that budget.

**Limit.** The general question covers mixed tensor graphs. The constructive
guarantee assumes two independently provisioned resources with integer cost
units. It needs actual feasible plans and does not infer them from topology
alone. It gives no measured cost or speedup.

## What the family tells the designer

The [core note](../../../notes/core/price-of-generality.pdf)
([source](../../../notes/core/price-of-generality.tex)) separates the cost of
the most demanding graph in isolation from the extra cost of supporting
incompatible requirements on one device. For the same input and output
contracts, compare the best separately compiled programs on each device.
The compiler may choose different programs for different graphs. A runtime
policy pays for its observations and recovery.

For two independently priced resources, the note constructs a shared device
from feasible programs for pairs of graphs. If each graph accepts an interval
of budget splits at the largest pair optimum, that optimum suffices for the
family. Gaps can break this conclusion. Their size in witnessed programs
bounds the extra budget sufficient to combine the choices. The proof and
counterexample concern installed cost. The unpriced effects on timing and
quality need their own evidence.

## What would count as a useful dissertation result?

The [program construction and result-memory proposal](graph-to-precision-design.md)
give a first restricted answer. The method uses prerequisites and live
reservations. Its application still needs evidence of receiver obligations
and a whole-device comparison.

Derive a repeatable design decision for a specified class of mixed graphs.
Demonstrate it through one original accelerator architecture or subsystem
and, preferably, a second application with materially different constraints.
A single domain with a strong result is sufficient. The two-resource theorem
is useful where its assumptions hold. No application must be forced into
that model.

1. State the task quality, input set, latency or sustained rate, and the
   physical resources held fixed. Describe the graph properties shared
   across the domain and the counterexamples that fall outside it.
2. Infer which changes are legal from the dependencies, numerical sensitivity
   and timing of the receivers. Identify what the compiler can already
   achieve on the reference device, including alternative convolution
   lowerings, tiling, fusion and recomputation.
3. Derive a hardware proposal. Specify the path between matrix operations,
   vector operations and storage. Include hardware activation quantization,
   where its statistics become available, who needs higher precision, and
   the cost of conversion, buffering and fallback. Give a bypass condition.
4. Predict where the design should win and where it should fail. Compare
   at matched quality and resources, including a strong compiler on both
   devices. Separate the effect of specialization from relaxing workload
   coverage. Verify the prediction on withheld graphs or operating points.
   Report cycles and usable capacity separately. A device model needs
   explicit limits, even when no silicon measurement is available.

## Two provisional application domains

These are hypotheses for choosing a domain. A network name or an operation
count alone cannot establish that the domain satisfies them.

| Candidate | Structural condition to establish | Decision the method should generate |
|---|---|---|
| On-device image generation | Repeated denoising stages have graph regions with different precision needs and reusable layouts. Some branches can accept compressed activations before the last reader. | Which data can stay local across matrix and vector stages, and where should a hardware quantizer operate to reduce peak storage or generation latency? |
| Streaming video enhancement | Causal frame dependencies require state to survive between frames under a sustained deadline. Later readers may amplify a small storage error. | Which temporal state can remain compressed, what high-precision path is needed, and how should storage and transfer service be divided to meet the frame deadline? |

The first proposed design would address data shared within a computation.
The second tests whether the decision still works when data must survive
between successive computations. If both turn out to exercise the same
constraint, the second has little value as a test of transfer. If a
compiler-only solution matches either proposal, retain the result and
revise the claimed need for that hardware.

## Boundary of the contribution

For a target family T inside a broader family F, a lower bound for F above
a constructive upper bound for T certifies a saving from narrowing coverage.
A device supporting F at a lower bound for T excludes such a saving.
Overlapping bounds may leave this open. A specialization can still be
valuable at fixed cost if a separate timing comparison supports it.

An original architecture can combine established mechanisms. Identify which
design choice follows from the method, what evidence supports it and what
the strongest existing alternative already achieves. Equivalence of one
[affine rewrite](affine-baseline-equivalence.md) settles only that primitive.
Neither the general optimization definition nor a combination of familiar
blocks alone establishes novelty.
