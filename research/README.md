# What must survive until a decision?

[Dissertation map](program/README.md) · [Findings and limits](program/SYNTHESIS.md)

[How to maintain this map](../CONTRIBUTING.md)

[All output panels](results.md#one-window-for-all-output-panels)
share the early window. [Double buffering](results.md#when-ordinary-overlap-is-optimal)
can eliminate the margin. Use the complete projection to decide
whether an addressed weight write is worth pursuing.

[Where a weight load may start](results.md#choosing-a-refill-destination)
determines how many early predictions need to coexist. A fixed
address can suffice if time and pending storage are both available.

[Instruction budgets](results.md#one-early-issue-for-four-scales)
give a sharp width threshold and a choice between common-case
and worst-case predictions. [MobileNetV2](applications.md#mobile-scale)
checks the arithmetic and a control with no free issue slots.

[Shared scale decisions](results.md#one-projection-two-resource-prices)
link retained responses and matrix repair directly. The most
efficient prediction for repairs can make extra metadata necessary.

[Required bits](results.md#simultaneous-interface-widths)
follow from the dimension of all future responses for a class
of real tensor graphs. Pricing a finite activation alphabet or
a deadline requires a different step.

[Delayed rounding](results.md#fixed-and-adaptive-corrections)
gives an exact capability curve for joint quantization and matrix
execution. [Two projections](applications.md#service-through-the-second-projection)
show when ordinary bias support suffices and saturation invalidates it.
[Response classes](results.md#how-many-packets-can-share-a-correction)
then bound an entire class of reordering and prediction strategies.

[Exchange order](results.md#the-price-of-sending-before-pairing)
changes the price with both owners fixed. [Final interactions](results.md#final-interactions)
bound arbitrary messages. [Joint synthesis](results.md#choosing-positions-jointly)
and [fusion](results.md#only-the-fused-answers) select what can be omitted.
An [observed layout effect](applications.md#shared-source-context) disappears
at [another output](applications.md#context-expansion).

[Directional communication](results.md#directional-product)
allows arbitrary interaction with the owner of the other operand.
It needs no prescribed internal matrix format.

[Shared residual input](results.md#identity-path-storage) distinguishes
the branch that preserves a value from the branch that forces a delay.
[Two read widths](results.md#two-read-widths) gives an exact code.
[Read count](applications.md#reversible-taps) determines which width to use.

[Adaptive source replay](results.md#adaptive-spatial-replay) and
auxiliary transfers obey the same combined growth law under
the stated packet and first-visit constraints.

[An independent decoder](applications.md#taesd-residual-output)
tests the receiver through a skip and ReLU. [Scale spacing](results.md#distance-between-scales)
gives a further deduction at unchanged arithmetic.

[Equal nominal graphs](results.md#two-dense-filters) can require different
buffers. A second reader of the rounding residue changes the decision.

[Both orders](results.md#two-ordered-interfaces) jointly set the rate of
auxiliary transfers for mandatory packets. A fused summary can
remove the delivery obligation.

[Neighboring reductions](results.md#neighboring-reductions)
change which software schedule is cheaper even when the arithmetic
within each comparison is fixed.

[Source order](results.md#source-order-and-auxiliary-traffic)
links a numerical requirement to a range of selectable rows.
[Graph feasibility](program/derivations/producer-order-decision.md)
sets the remaining test before a hardware proposal.

[Unfinished windows](results.md#unfinished-windows) use the
future values of a local operator to force a scale and expose a
difference in the rounded output. [Replay](applications.md#window-replay)
changes the feasible program.

[A schedule from the receiver](results.md#one-schedule-for-every-storage-cut)
derives the extra storage needed when another branch keeps the source.
[Late control](results.md#when-an-address-can-replace-advance-information)
tests whether the request can arrive after the write.
[One compiled program](results.md#storage-and-traffic-in-one-program)
fits the writer and prices the replies to the consumer.

[Which addresses must remain selectable?](results.md#replay-control)
relates the [trained projection](results.md#trained-terminal-contrast)
to replay. A tighter prediction requires a common request.
[Regeneration](results.md#regeneration-across-residual-blocks)
prices a compiler reopening a shorter description.
[Early group release](results.md#early-group-release) shows
what can survive a change of schedule.
[Scale storage](results.md#scale-storage-and-access) prices
the width and access pattern of an alternative representation.
[Feeding the matrix unit](results.md#reuse-and-the-projection-deadline)
shows why saved bytes need not advance the last issue.
[Weight and activation precision](results.md#activation-effects-with-quantized-weights)
can interact even at fixed activation widths. The
[scale decision](results.md#scale-choice-across-a-stream-boundary)
links the comparison objective to early storage.
[An early conversion](results.md#early-activation-conversion) changes
the map to fit a smaller boundary record.
[Approximate responses](results.md#distortion-under-limited-early-memory)
bound the cost of imitating a delayed conversion.

[Start at the final tensor](results.md#whole-vector-replay) to see how
normalization can force retention even after an arbitrary early
calculation. [The certificate](applications.md#late-group-certificate)
separates the topology, numerical witness and memory layout.

[Start with the hardware decision](results.md#five-cuts-for-a-local-memory-interface)
when positions, lifetimes and service windows are known. Compare
only schedules that satisfy the same numerical contract.

[Two instants](results.md#two-instants-and-both-copy-directions)
give an assignment and a lower bound for one shared dependency,
including traces with overlapping groups of resident weights.

[A second weight context](applications.md#resident-return) can
reverse the design decision by changing the schedule itself.

[Expansion and contraction](results.md#two-cuts-of-an-expansion)
give the complete chain from a global dependency to a compiler
construction and a conditional memory design.

[Persistent values](results.md#permanent-slots-and-live-copies)
determine whether the same physical slot can stay dedicated. This
changes the price of flexibility even when every peak is unchanged.

[The finite projection](applications.md#finite-projection) tests
whether a peak actually requires flexible banks. An ordinary placement
can tie the best service if the producer and vector path support it.

[Start with the compiler](results.md#one-global-dependency) for a
repeated local DAG with one shared event. It derives when a matrix
operation can move, when it must run twice and when a narrower
input changes the required bank roles.

[Transfer overlap](results.md#overlap-and-bank-choice) turns an input
and sum tradeoff into intervals of bank assignments that can hide traffic.
The worked example charges staging and the change of role.

[Graph release](results.md#graph-release) distinguishes a mandatory
wait for a vector result from a wait created by one compiler order.

[Changing the role of memory](results.md#switchable-storage) compares a
family of switchable interfaces with all fixed splits. It prices both
displaced sums and repeated reads of a displaced input.

The [matrix panel bound](results.md#matrix-panel-traffic) connects arithmetic
order to the traffic needed to keep intermediate results local.
The [shared input bound](results.md#opening-shared-projections) then asks
which memory is needed while the producer is still issuing inputs.
The [joint result](results.md#operand-residency) gives a design rule
for a nonlinear stage between two matrix products.
Check the [copy schedule](results.md#staged-operands) before adding a bypass.
[Precision by producer order](results.md#precision-by-producer-order)
links the receiving operation to the placement, format and timing of a record.
The [gate comparison](results.md#gate-dependent-choice) separates a
robust guarantee from error after the actual rounded operation.

The [family design question](program/derivations/price-of-generality.md)
links the information required by later readers to choices about which
hardware capabilities to retain together. The
[matched affine control](program/derivations/affine-baseline-equivalence.md)
shows why reproducing a numerical representation leaves the architectural
choice open.

The [design argument](program/derivations/graph-to-precision-design.md)
connects [joint decisions](results.md#restoring-precision) to the
[state needed for a shared write](results.md#state-for-shared-reductions).
A [gated product](results.md#precision-before-a-gate) can require additional
information even at a fixed output tolerance. Before collecting it, test
[what the downstream operation can correct](results.md#observations-and-corrections).
A [rule for unseen inputs](results.md#placing-a-correction) then determines
when a shared correction works before all readers and when to move it
to a particular branch. The [correction budget](results.md#correction-budget)
tests whether the error directions fit before the gain is known.
[Read order and live state](results.md#reading-before-release) derive
the cost of learning a gain from the same stream that feeds a product.
[Precision and issue order](results.md#precision-and-issue-order) show
when the activation format must also influence which gate arrives first.
[One output deadline](results.md#one-output-deadline) derives the
conflict from the two branches and gives a counterexample at the same shapes.
[Collective error](results.md#collective-error) extends the test to
small contributions and a consumer that can accept intermediate sums.
The [routing decision](results.md#routing-and-retention) then asks
how much selection work can precede a transfer when both share a deadline.
The [score test](results.md#score-observations) prices what a maximum
can actually reveal in that window.
[Finite activation codes](results.md#finite-activation-codes) ask
whether that information is needed after the remaining vector operations.
Equal per-channel bounds can hide different joint transfer costs.
The [shared producer](results.md#shared-matrix-producer) determines
which alternatives can occur with the same visible activations. It
also gives a direct approximation to the signed term.
The [SANA check](results.md#recomputable-data) excludes that signal
at a gated residual and distinguishes the need to retain data from the
cost of recomputing it.
The [final-time test](results.md#final-completion) asks whether any
continuation can exploit earlier data after both schedules are optimized.
It also bounds the error from admitting impossible continuations.
For a single graph [runtime precision feedback](results.md#precision-feedback)
can reduce service when different inputs require different refinements.
The union across simultaneous readers determines the demand on each input.
[Compiler placement](results.md#feedback-and-prefetch) can change where
that demand becomes visible. Bounds from the physical inputs still apply
if all paths to the final output are counted.
In [text-conditioned generation](results.md#shared-conditioning)
one prompt feeds many projections. Count the joint possibilities at
the source before treating layers as independent.
A [short recovery window](results.md#limited-reconstruction) can still
force expansion. The required storage depends on which outputs remain
possible and how the final operation separates them.
With [all operands resident](results.md#arithmetic-recovery), a joint
input footprint determines the residual product count for a variable
filter. A late choice of one row can instead favor mixed partial sums.
For a [late scale](results.md#late-activation-scale), the kind of
information stored determines whether the weights must be read twice.
[Spatial admission](results.md#spatial-admission) shows how the window
dependencies and known weights determine the live storage comparison.
[Projection service](results.md#projection-service) separates that
storage decision from the need for concurrent arithmetic.
The [temporal test](applications.md#temporal-projection) preserves the
integer output while distinguishing the two hardware decisions.

An accelerator receives an activation, uses it in a matrix product and
releases its storage. A later residual addition can cancel a discrepancy.
A normalization can change which part of that discrepancy matters. Could a
summary made before release tell us whether the cheaper execution is safe?

[Find notes by experiment](evidence.md) · [Foundations](foundations.md) · [Results](results.md) · [Limits](limitations.md) · [Applications](applications.md)

## From graphs to hardware

**Which capabilities can a device give up and still run every graph in a
workload family?** Fix output quality, deadlines and inputs before comparing
designs. For local image and video generation, a convolution-heavy decoder
and a graph with long residual paths can impose different constraints.

| Step | What passes to the next step | What could invalidate the inference |
|---|---|---|
| 1. Identify the downstream operation | [Distinctions the receiver needs](foundations.md#common-futures) constrain acceptable errors and retained information. | A different normalization or a second reader changes the test. |
| 2. Compare implementations | [Precision and fallback](results.md#commitment-and-fallback), [im2col and Winograd](../notes/supporting/winograd-im2col-hardware-comparison.pdf) give alternative ways to implement an operation. | A cheap choice may need information that arrives after issue. |
| 3. Price a schedule | [Reader lifetimes](results.md#last-read) and [mandatory transfers](applications.md#a-quantitative-rejection-test) constrain a particular implementation. | Reordering or recomputing can remove a specific overlap. |
| 4. Derive a graph requirement | At fixed capacity take the least cost over **all** eligible plans. | An unexamined legal plan can defeat a claimed lower bound. |
| 5. Derive a device requirement | For separately compiled graphs take the largest of those minima. [Representative graphs](results.md#representative-graphs) can preserve this requirement. | A common policy chosen before the graph is known can cost more. |

**Open problem.** Which structural dependencies force a resource cost
under every admissible transformation? A prediction derived from such a
dependency needs a held-out test. A counterexample at step 3 sends the
analysis back to step 2. A new accuracy requirement sends it back to step 1.

## Information needed for a decision

[Start with the argument](foundations.md#from-an-output-contract-to-a-memory-prediction) if the output contract is new.
[Check the experimental claims](applications.md#what-the-evidence-can-support) against the strongest available controls.
[Choose a memory bound](results.md#choosing-a-memory-bound) by input order,
available continuations and whether the tolerance decreases with length.

```mermaid
flowchart TD
    G["What future decisions can separate two histories?"] --> O["What can be observed before release?"]
    G --> R["Which input differences can reach the output?"]
    R --> P["Which groups have already arrived?"]
    R --> T["What can a later hint or residual expose?"]
    P --> M["Which summaries support every update?"]
    T --> M
    O --> C["Check output quality, lifetime, capacity and time"]
    M --> C
```

The proof paths below give conditions for each step. A memory bound
alone cannot establish a timing gain.

| If you want to understand… | Follow this path |
|---|---|
| Why equal low-bit codes can lead to different decisions | [Common futures](foundations.md#common-futures) → [lost distinctions](limitations.md) → [overlapping convolution windows](applications.md#convolution) |
| Why a one-bit answer may be expensive | [Observation work](results.md#observation) → [early eligibility](applications.md#matrix-decisions) |
| Why the same matrix product can need different storage | [Threshold geometry](results.md#matrix-memory) → [order and receiver](results.md#order) → [panel order](applications.md#panel-order) |
| When intermediate values can share a physical address | [Last read and next write](results.md#last-read) → [eight-tile convolution](applications.md#in-place-inverse) |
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
| When several counts can share one counter | [Terminal tolerances](results.md#parallel-counts) → [two-coordinate construction and lower bound](../notes/supporting/parallel-counting-and-tolerance.pdf) |
| How to tell which earlier inputs can share the current counter | [One residual test](results.md#one-residual-test) → [unfinished products and the additive control](../notes/supporting/memory-of-future-responses.pdf) |
| When constants still allow an order comparison | [Finite separation](results.md#finite-product-bounds) → [direct proof and rounding rules](../notes/supporting/finite-memory-bounds-for-open-products.pdf) |
| When two orders with the same cut ranks have different costs | [Quadratic decisions](results.md#quadratic-decisions) → [zero slopes and optimal ordering](../notes/core/quadratic-decisions-and-vanishing-slopes.pdf) |
| How to prove a memory cost for a new graph | [Motion of a decision boundary](results.md#moving-decision-boundaries) → [matrix norm, RMS and centered normalization](../notes/core/decision-boundaries-and-streaming-memory.pdf) |
| Can the controller still act on that answer? | [Commitment and fallback](results.md#commitment-and-fallback) → [late layout and accuracy](applications.md#matrix-decisions) |
| Where the argument stops | [Counterexamples and controls](limitations.md) → [three quantitative comparisons](../code/README.md) |
| What earlier work already supplies | [Foundations and closest approaches](../literature/README.md) → [paper records](../literature/README.md#paper-index) |

The [notes](../notes/README.md) contain derivations and sources. The
[experiment guide](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/comparisons.md)
connects related tests. The [manuscript](../publications/gemm-simulator-accuracy/README.md)
studies numerical differences in simulation. Agreement on that workload
alone cannot certify a new precision choice.
