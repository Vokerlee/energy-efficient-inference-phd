# Research notes

[Dissertation map](../research/program/README.md) · [Findings and limits](../research/program/SYNTHESIS.md)

[Research map](../research/README.md) · [Claims and limits](../research/limitations.md) · [Related experiments](../research/applications.md) · [Look up a report](../research/evidence.md)

To follow a note into the [experiment tree](https://github.com/Vokerlee/tensor-inference-experiments/blob/ce89e554e6d36a0a2da1a09ff578939ca7d9708e/reports/guide/README.md),
search its title in the [citation index](../research/evidence.md).
The topic gives the shared conclusion and limit. The collection lists
related cases. The report itself opens at the evidence revision.
From the repository root, try `python3 research/navigate.py --evidence winograd`.

Read [Core](#core) for the main argument. Use [Supporting](#supporting)
to revisit one assumption. Consult [Others](#others) for a specific case.

For a calculation from the final output to a banked memory, start
with step 71. Step 72 tests the storage prediction under trained
coefficients. Step 73 prices the choice of replay addresses in
both models. Step 74 allows regeneration from an earlier source.
Step 75 permits individual group release and partial sums.
Step 76 prices a change of representation and of access unit.
Step 77 tests the two codes against the same matrix reader.
Step 78 returns to the preceding numerical decision.
Step 79 prices the information needed for one scale bit.
Step 80 constructs an early alternative to waiting for a shared scale.
Step 81 asks what a fixed memory budget can preserve approximately.
Step 82 goes from a required output to a program using a surviving
copy and a minimum amount of local state at every time.
Step 83 decides when a late choice of read addresses achieves
the same retained size as knowing the requested operation early.
Step 84 compiles the record as free memory changes and prices the
link to a remote decoder. It explains when to move the update
to the source.
Step 85 derives a spatial cut even when the program chooses its
order. It separates early inputs using real continuations of a
rounded window and prices fixed and adaptive rereads separately.

Step 86 turns that result into a traffic law for bounded spatial
choice. It locates the columns to keep between two phases of a
local graph and tests when the producer can supply that order.

Step 87 gives a matching bound when delivery is constrained too.
The smaller range of selectable rows limits the savings. A fused
summary can invalidate this conclusion.

Step 88 holds the graph and weight histograms fixed. Rounding
can enable grouped sums, until another consumer needs the residue.

Step 89 tests a different decoder past a skip and ReLU. It
derives a second decision from the spacing of the possible scales.

Step 90 permits untagged adaptive rereads. A source visit can
replace a saved record, but the same two ranges still govern the
combined worst-case traffic in the proved class.

Step 91 keeps both residual branches dependent on one input.
The bypass preserves distinctions lost by quantization and
the main branch can keep their delivery pending. Step 92
derives a shared record with a narrow read for the first branch
and a lossless read for the bypass. Step 93 selects a record
from the actual read count and checks physical service.
Step 94 drops the record interface entirely and prices communication
between sites with private matrix operands. Step 95 recovers the
total cost from a final derivative test and applies the same test
to softmax followed by aggregation. Step 96 tests both output
sites of a trained block with a common source and gives a
finite-width placement decision. Step 97 turns two neighboring
reads into an optimal choice of messages at high accuracy.
Step 98 drops the requirement to return the projections. It
derives the extra cost of a global operation in a fused graph.
Step 99 checks when a quantized projection absorbs the update
in whole transfers. Step 100 fixes both owners and asks which
dependencies between messages are worth supporting. Step 101
prices which correction routes can be prepared before the reply.
Step 102 applies a single correction to a two-matrix schedule
and tests when waiting is competitive. Step 103 derives how
many packets can share a correction after saturation even if
the compiler prepares and reassigns predictions. Step 104 returns
to the common question of retained bits, separating a graph
of operations from the topology used to execute it. Step 105
joins the finite storage and correction questions for the
same maximum-based scale rule. Step 106 derives a compiled program
and its issue budget from the possible conversions. Step 107
tests whether the weights can be supplied within that budget.
Step 108 prices every output panel together and determines
when a local saving should be rejected as a design rationale.
Step 109 gives a stronger control when two weight banks coexist.

[Fixed histograms](supporting/which-window-bounds-survive-a-fixed-histogram.pdf)
test the product assumption behind the raster lower bound.
[Neighboring reductions](supporting/two-orders-between-residual-normalizers.pdf)
show why a fast standalone window need not make a faster block.

Compare step 67 for a different rule about access.

For dynamic quantization start with step 70. It compares a block
decision with arbitrary scalar maps. Step 69 explains the role of
the scale and step 68 the extra vector reader.

For filtering read steps 56 and 57 together, first the required
responses and then the width of the multiplier. Step 58 turns the
three-axis case into a storage and service decision. Step 59 prices
the layout information when overlapping windows choose different codes.
Step 60 prices the best spatial schedule with resident panels.
Step 61 derives the exact cost of a floating-point return in a
restricted digit protocol. Start there for the role of graph sharing.
Step 62 links the time of a decision to the depth of the result store.
Use step 53 for known schedules and step 55 for late observations. Step 54
shows how the receiver contract restricts packing. Step 52
gives explicit copy volumes for a single handover.
For the worked matrix example, read step 50. It derives the
choice between compression, copies and changing the memory interface.
Step 51 challenges it with a second resident weight context.
Step 47 derives the compiler
and the architecture decision. Step 48 tests finite service and
shows when ordinary placement can replace reassignment. Step 49 derives
how many physical slots must change role when live data persist.
Steps 44–46 establish the underlying
storage and timing bounds. Step 46 derives a service
threshold when compute can hide transfers. Step 45 derives a storage
conflict from vector dependencies under arbitrary row order.
Step 44 prices a change of
bank role against every fixed partition in a blocking service model.
Step 43 uses a receiver
contract to choose which group to protect and when to produce it.
The [gate test](supporting/when-a-gate-changes-the-precision-choice.pdf)
checks whether the choice has to change at runtime.
The [memory split](supporting/memory-split-and-weight-programs.pdf) explains why store prices interact. Step 42 combines both sharing axes
and prices source eviction across a nonlinear chain. The
[staging control](supporting/when-staged-reads-match-a-direct-route.pdf)
tests whether a direct route is necessary. Step 41 prices the
transition from shared inputs to live outputs. Step 40 finds the cheapest legal
trade between retaining weights and keeping partial sums. Step 39 derives a
streaming integer projection and the exact cost of delaying the scale
decision under a one-bank constraint. Step 38 derives
the cost of arithmetic recovery with full access. The
[spatial application](supporting/spatial-admission-before-scale-selection.pdf)
uses step 39 to decide which convolution prefixes fit. The
[serial control](supporting/when-a-second-projection-pays.pdf) tests whether a
second arithmetic path improves their service. Step 37 prices storage
under limited access after a late choice. Step 36 tests feedback
after prefetch and compiler placement. Step 35 derives the
value of feedback for activation precision. Step 34 tests whether
an earlier result can shorten the whole graph. Start at step 33
when activations and a sign share one matrix input. Step 32 treats
the precision needed when a branch signal is missing. Step 31
prices a maximum computed from scores. Step 30 allows arbitrary questions
about the final index. Step 29 bounds memory when no single activation
decides the output.
Step 28 derives a conflict from output dependencies and a common deadline.
Step 27 prices the choice of order at a fixed handoff.
Step 26 gives conditions under which one fixed order suffices.
Step 25 derives the exchange between early information and correction rank.
Step 24 gives a correction rule that applies across inputs.

For the shortest route through the memory results, read steps 1, 15 and 16
below. Then [choose a bound](../research/results.md#choosing-a-memory-bound)
for the schedule and output test. If accuracy varies, distinguish
[late queries on a sum](supporting/resolution-and-return-frequency.pdf)
from [one final residual](supporting/memory-of-future-responses.pdf).

## Core

**What must an accelerator remember to decide whether a cheaper computation
will keep the final output within tolerance?**

Consider an activation that is about to leave a buffer. The accelerator
could keep a short summary, use a lower precision for a matrix product,
or preserve more data until it knows how the result will be used. A later
sum can cancel an error, and a normalization can change its effect.
The first sixteen notes follow that decision from the graph to the bits
in a streaming accumulator. Step 17 returns to a shared device for a family.

| Read in order | What the argument establishes |
|---|---|
| 1. [Decisions across a graph](core/decision-memory-across-cuts.pdf) · [TeX](core/decision-memory-across-cuts.tex) | Two histories can share a state only if each common future permits a common answer. A summary must also support the next update. Minimizing each stage separately can fail. |
| 2. [Work before storage](core/observation-work-and-bits.pdf) · [TeX](core/observation-work-and-bits.tex) | A short answer can require substantial computation before the input disappears. A maximum reduction gives a tight storage bound under a restricted set of operations. |
| 3. [Memory for a matrix decision](core/matrix-threshold-memory-profile.pdf) · [TeX](core/matrix-threshold-memory-profile.tex) | The remaining matrix columns determine which directions can still interact with the prefix. Reachable threshold crossings determine the leading bit cost as the decision band narrows. |
| 4. [Order and the receiving operation](core/matrix-order-and-vector-receiver.pdf) · [TeX](core/matrix-order-and-vector-receiver.tex) | The same matrix product can require different amounts of state under two input orders. The difference depends on the norm tested downstream. |
| 5. [Precision of retained directions](core/retained-directions-and-roundoff.pdf) · [TeX](core/retained-directions-and-roundoff.tex) | For a specified update, alignment across steps changes the rounding precision needed even when every cross block has the same singular values in both examples. |
| 6. [Optimal memory and delayed choice](core/optimal-memory-and-interaction-duration.pdf) · [TeX](core/optimal-memory-and-interaction-duration.tex) | For the pair in step 5, interaction duration changes the optimal joint state count even with arbitrary deterministic updates. A late choice of panel can require both memory budgets on the same input. |
| 7. [Which bit to reveal and when](core/receiver-and-hint-timing.pdf) · [TeX](core/receiver-and-hint-timing.tex) | For shared additive inputs, relate the projections still visible to later consumers to the input grid and disclosure time. A finite example changes the preferred hint after normalization. |
| 8. [Selection from the activation](core/activation-dependent-routing.pdf) · [TeX](core/activation-dependent-routing.tex) | A direction removed by normalization can determine a tie. The possible differences between subsequent branch updates determine which comparisons must survive. |
| 9. [Joint state and directed margins](core/joint-state-and-directed-margins.pdf) · [TeX](core/joint-state-and-directed-margins.tex) | Count how many comparison keys one state can serve. A matching additive update for two branches separates the cost of certifying a decision from that of reporting the exact route. |
| 10. [Joint compatibility of downstream responses](core/joint-compatibility-of-receiver-responses.pdf) · [TeX](core/joint-compatibility-of-receiver-responses.tex) | For a common accumulated level and late context, derive a cycle test for using one set of shifts. Equal pairwise tolerances can conceal different memory orders. |
| 11. [A nonlinear receiver after a reduction](core/monotone-receivers-and-streaming-memory.pdf) · [TeX](core/monotone-receivers-and-streaming-memory.tex) | Use the shape of the conflicting endpoint pairs to bound memory and construct updates. For a ReLU test, one bit at every isolated cut can coexist with a logarithmic streaming cost. |
| 12. [Shared inputs and decision directions](core/shared-inputs-and-decision-directions.pdf) · [TeX](core/shared-inputs-and-decision-directions.tex) | For repeated finite vector inputs, derive the leading bit cost from sign-changing chords. Compare the actual decision with a certificate using a menu of linear intervals. |
| 13. [Conditional dimensions and input order](core/conditional-dimensions-and-input-order.pdf) · [TeX](core/conditional-dimensions-and-input-order.tex) | When groups arrive one at a time, prove which directions survive after earlier groups are known. Use this dimension to order freely permutable phases. |
| 14. [Quadratic decisions and vanishing slopes](core/quadratic-decisions-and-vanishing-slopes.pdf) · [TeX](core/quadratic-decisions-and-vanishing-slopes.tex) | Use the variation of the remaining response to choose an input order at increasing accuracy. A slope near zero can change the optimal state count. |
| 15. [Decision boundaries in a tensor graph](core/decision-boundaries-and-streaming-memory.pdf) · [TeX](core/decision-boundaries-and-streaming-memory.tex) | Use the motion of downstream decisions for a lower bound. Match it with a description that the controller can update. Apply both tests to a matrix norm and nonlinear receivers. |
| 16. [Precision deadlines and fallback memory](core/precision-commitment-and-fallback-memory.pdf) · [TeX](core/precision-commitment-and-fallback-memory.tex) | Check whether a decision is possible before issue. Price the requirement to recover an exact product or the original operand when the narrow action is rejected. |
| 17. [The cost of supporting a graph family](core/price-of-generality.pdf) · [TeX](core/price-of-generality.tex) | Separate individual difficulty from incompatible requirements. Construct shared hardware from pairwise designs and quantify the effect of gaps in resource substitutions. |
| 18. [From graph dependencies to hardware budgets](core/substitutions-from-graph-dependencies.pdf) · [TeX](core/substitutions-from-graph-dependencies.tex) | Generate programs from prerequisite closures. Bound the cost of combining individual choices and identify when the design is optimal. |
| 19. [Precision at the last safe write](core/precision-at-publication.pdf) · [TeX](core/precision-at-publication.tex) | Derive the joint effect of observation timing and width groups on result storage. Test fixed layouts and the information needed for a smaller store. |
| 20. [When restoring precision breaks an output guarantee](core/precision-fallback-on-graphs.pdf) · [TeX](core/precision-fallback-on-graphs.tex) | Derive directed fallback requirements from output tests. Compare a packet mask, sequential decisions and a common correction on the same inputs. |
| 21. [How shared tensor reductions set the memory of a streaming quantizer](core/state-for-shared-reductions.pdf) · [TeX](core/state-for-shared-reductions.tex) | Bound working bits across all fixed production orders. Match the scaling by tiled feedback and distinguish sum from mean tolerances. |
| 22. [Where to discard precision in a gated tensor graph](core/precision-placement-for-gated-tensors.pdf) · [TeX](core/precision-placement-for-gated-tensors.tex) | Use the product error to force a side record. Bound peak state and derive a safe release rule for scratch stored in future output slots. |
| 23. [When extra observations and extra correction modes help each other in a tensor graph](core/observations-and-correction-modes.pdf) · [TeX](core/observations-and-correction-modes.tex) | Separate information from correctable error. Test whether finer observations gain value when more corrections are enabled. |
| 24. [Where can one correction reduce quantization error for every matrix reader?](core/safe-correction-before-matrix-readers.pdf) · [TeX](core/safe-correction-before-matrix-readers.tex) | Derive the smallest safe projection containing chosen modes. Relocate a mean correction at padded windows and bound the attainable benefit. |
| 25. [How much correction must survive a late channel normalization?](core/rank-and-row-crossover.pdf) · [TeX](core/rank-and-row-crossover.tex) | Derive the early dimension from legal continuations. Reject whole families of low-rank and exact-row corrections at matched output error. |
| 26. [What must be read before a tensor can be released?](core/reading-before-release.pdf) · [TeX](core/reading-before-release.tex) | Derive the remaining error directions from unread packets. Optimize the order at a shared memory limit and identify when a fixed schedule is sufficient. |
| 27. [When should activation precision change the order of matrix updates?](core/precision-and-issue-order.pdf) · [TeX](core/precision-and-issue-order.tex) | Bound the memory required by any encoding for a menu of issue orders. Construct a strict separation using an observed precision mask and a late vector reduction. |
| 28. [When a common output deadline forces precision-dependent issue order](core/deadline-and-precision-order.pdf) · [TeX](core/deadline-and-precision-order.tex) | Derive mandatory reads from final output sensitivity. Compare a causal pair rule to arbitrary fixed gate lists and construct a row-wise bypass. |
| 29. [What must survive when each contribution is smaller than the output tolerance?](core/collective-error-and-unread-inputs.pdf) · [TeX](core/collective-error-and-unread-inputs.tex) | Bound the information left after partial reads. Compare independent and shared signs, then transfer row sums across the interface at the same deadline. |
| 30. [How much of a future branch should a device resolve before moving activations?](core/routing-and-retained-activations.pdf) · [TeX](core/routing-and-retained-activations.tex) | Choose a shared receiver record and an early route partition under two deadlines. Derive when approximation permits a smaller record. |
| 31. [How the computation of a maximum changes activation placement](core/score-observations-and-placement.pdf) · [TeX](core/score-observations-and-placement.tex) | Separate the caching bound from the cost of resolving a maximum. Optimize comparisons and transfers under one deadline. |
| 32. [When one branch bit changes the precision of an activation record](core/finite-activation-codes-at-branch-boundaries.pdf) · [TeX](core/finite-activation-codes-at-branch-boundaries.tex) | Derive the number of bits from the output rows that reach their error limits together. Compare a paid branch signal with arbitrary finite payload codes. |
| 33. [What can a producer recover before sending a gated tensor?](core/shared-producer-and-branch-information.pdf) · [TeX](core/shared-producer-and-branch-information.tex) | Derive the cost threshold for observing a binary decision, the exact error without it and an attainable finite transfer test on a common matrix input. |
| 34. [When does an earlier tensor result reduce final completion time?](core/end-to-end-value-of-early-results.pdf) · [TeX](core/end-to-end-value-of-early-results.tex) | Compare optimized plan sets, bound the effect of unrealizable workloads and derive effective releases for an ordered shared port. |
| 35. [How much feedback should control activation precision?](core/feedback-and-activation-precision.pdf) · [TeX](core/feedback-and-activation-precision.tex) | Derive the optimal serial cost of refinement under arbitrary interaction and show how simultaneous dense attention queries change the decision. |
| 36. [Can a compiler eliminate feedback for activation precision?](core/precision-feedback-under-compiler-placement.pdf) · [TeX](core/precision-feedback-under-compiler-placement.tex) | Bound arbitrary coded transfers from physical input locations and reveal times. Construct an optimal prefetch policy on a single ideal interface. |
| 37. [When does a short reconstruction window force more storage than the source?](core/storage-under-limited-reconstruction.pdf) · [TeX](core/storage-under-limited-reconstruction.tex) | Link final accuracy, support overlap and raw versus retained reads. Derive matching storage orders for selected matrix rows and spatial regions. |
| 38. [How much work can retained state save when all operands are still available?](core/reconstruction-with-full-operand-access.pdf) · [TeX](core/reconstruction-with-full-operand-access.tex) | Derive the minimum remaining variable products for spatial outputs and the optimal mixed partial sums for a late row choice. |
| 39. [Projecting activations before the scale is known](core/shared-preprocessing-and-late-scales.pdf) · [TeX](core/shared-preprocessing-and-late-scales.tex) | Choose between deferred weight reads and a narrow correction sum. Prove the traffic tradeoff and an exact state minimum for a specified width. |
| 40. [When should a matrix unit keep its partial sums?](core/weight-programming-and-accumulator-spills.pdf) · [TeX](core/weight-programming-and-accumulator-spills.tex) | Derive the exact transfer budget for fixed order and for freely permuted full groups. Separate exposure to weight traffic from the cost of arithmetic. |
| 41. [Memory while opening shared projections](core/memory-while-opening-shared-projections.pdf) · [TeX](core/memory-while-opening-shared-projections.tex) | Given a producer footprint, determine when to open every output sharing the same inputs. Prove a sharp gap between separate cuts and peak capacity. |
| 42. [Which operand should occupy the spare memory?](core/choosing-which-operand-to-retain.pdf) · [TeX](core/choosing-which-operand-to-retain.tex) | Derive the minimum number of weight programs for a streamed projection. Prove when backing some records preserves a more valuable source. |
| 43. [Precision by producer order](core/precision-by-producer-order.pdf) · [TeX](core/precision-by-producer-order.tex) | Derive the traffic price of a precision guarantee, the minimum number of early messages and the cost of delayed recoding. |
| 44. [How much local memory must change role?](core/how-much-local-memory-must-change-role.pdf) · [TeX](core/how-much-local-memory-must-change-role.tex) | Derive the minimum service of a contraction and expansion with a bounded change of bank roles. |
| 45. [Which storage conflicts survive arbitrary row order?](core/graph-release-and-the-price-of-retention.pdf) · [TeX](core/graph-release-and-the-price-of-retention.tex) | Convert displacement of raw inputs or sums to a weighted vertex deletion cost. |
| 46. [How much memory should be switchable when transfers overlap compute?](core/bank-choice-with-overlapping-transfers.pdf) · [TeX](core/bank-choice-with-overlapping-transfers.tex) | Derive the split intervals that hide transfers, then test a finite schedule against every fixed partition. |
| 47. [What must cross a global vector dependency?](core/one-global-dependency-and-many-local-graphs.pdf) · [TeX](core/one-global-dependency-and-many-local-graphs.tex) | Compile repeated mixed DAGs into resource loads, recover schedules and derive when input compression can replace switchable storage. |
| 48. [What is a result bank worth after a global reduction?](core/finite-panel-schedules-after-a-reduction.pdf) · [TeX](core/finite-panel-schedules-after-a-reduction.tex) | Derive the exact cost of weight changes and show which part of the peak a vector-readable raw suffix can replace. |
| 49. [Which live values force a bank to change role?](core/which-live-values-force-a-bank-change.pdf) · [TeX](core/which-live-values-force-a-bank-change.tex) | Recover permanent assignments, price copies and distinguish equal demand traces that require different amounts of flexible hardware. |
| 50. [What survives between two matrix operations?](core/two-cuts-for-an-expansion-and-contraction.pdf) · [TeX](core/two-cuts-for-an-expansion-and-contraction.tex) | Derive the storage gap over all single-visit orders. Construct a sector assignment, charge copies and bound the narrower code that can overturn the design. |
| 51. [Can a second weight context replace a change of memory role?](core/when-a-second-weight-context-replaces-a-bank-change.pdf) · [TeX](core/when-a-second-weight-context-replaces-a-bank-change.tex) | Derive the best split for a single return and the storage law for several freely selectable panels. |
| 52. [Two instants determine storage and copy cost](core/two-instants-determine-storage-and-copy-cost.pdf) · [TeX](core/two-instants-determine-storage-and-copy-cost.tex) | Construct a two-store assignment in O(n log n), identify the capacity missing at the handover and count both transfer directions. |
| 53. [Five cuts for a local memory interface](core/five-cuts-for-a-local-memory-interface.pdf) · [TeX](core/five-cuts-for-a-local-memory-interface.tex) | Map arbitrary lifetimes and service windows to all feasible memory splits. Choose one hardware design and a compiler plan per graph. |
| 54. [Which activation bytes determine capacity?](core/which-activation-bytes-determine-capacity.pdf) · [TeX](core/which-activation-bytes-determine-capacity.tex) | Locate the panels where lossless packing changes a fixed split and price the fallback. |
| 55. [What must the memory controller know before a graph branch?](core/causal-storage-and-the-price-of-early-information.pdf) · [TeX](core/causal-storage-and-the-price-of-early-information.tex) | Compile causal choices on a tree. Price an early signal and detect gaps between sector sizes. |
| 56. [Minimal filtering with different window codes](core/window-dependent-quantization-and-minimal-filtering.pdf) · [TeX](core/window-dependent-quantization-and-minimal-filtering.tex) | Turn local response dimensions into an exact shared filter grid for image and video stencils. Separate the effect of finite operands. |
| 57. [Exact filtering through a narrow port](core/exact-filtering-at-a-fixed-operand-width.pdf) · [TeX](core/exact-filtering-at-a-fixed-operand-width.tex) | Derive the two operand widths and the least cost of separate digit recovery. The direct comparison reverses between two and three axes. |
| 58. [A four-destination inverse for volume filtering](core/a-four-destination-inverse-for-volume-filtering.pdf) · [TeX](core/a-four-destination-inverse-for-volume-filtering.tex) | A change of coordinates trades an immediate eight-way update for four destinations and a final decoder. Compare the spatial queue and the full schedule. |
| 59. [What a window code must tell the accumulator](core/what-a-window-code-must-tell-the-accumulator.pdf) · [TeX](core/what-a-window-code-must-tell-the-accumulator.tex) | Intersect possible label groups to decide which coordinates can still mix. Four bits select one of fourteen layouts for eight sites. |
| 60. [When resident panels replace a return queue](core/when-resident-panels-replace-a-return-queue.pdf) · [TeX](core/when-resident-panels-replace-a-return-queue.tex) | A two-context service lower bound meets explicit spatial schedules. Splitting products can preserve the buffer bound. |
| 61. [How a shared input limits precision exceptions](core/how-a-shared-input-limits-precision-exceptions.pdf) · [TeX](core/how-a-shared-input-limits-precision-exceptions.tex) | Derive incompatible warnings from graph coefficients. One fixed bank of weights separates zero, one, two and three bits of control before the dot. |
| 62. [When one result slot replaces advance information](core/when-one-result-slot-replaces-advance-information.pdf) · [TeX](core/when-one-result-slot-replaces-advance-information.tex) | Test whether current eligibility suffices to meet a deadline. At fixed finite depth one extra slot can replace a growing advance message. |
| 63. [When saving a matrix issue changes the inverse transform](core/when-saving-a-matrix-issue-costs-an-output-slot.pdf) · [TeX](core/when-saving-a-matrix-issue-costs-an-output-slot.tex) | A two-bank factorization sustains every activation length under a port contract where all fixed square layouts can fall behind. |
| 64. [Which reads can save a discarded matrix result?](core/which-reads-can-save-a-discarded-matrix-result.pdf) · [TeX](core/which-reads-can-save-a-discarded-matrix-result.tex) | Test a schedule even against nonlinear adaptive updates. Construct one-write streams and trade cells for read ports at fixed rank. |
| 65. [When a quantized branch needs a side path](core/when-a-quantized-branch-needs-a-side-path.pdf) · [TeX](core/when-a-quantized-branch-needs-a-side-path.tex) | Derive the early bits and route them to banks. A high and a low bit query of equal width can require different storage even under joint coding. |
| 66. [When should an accelerator ask before returning a result?](core/when-an-accelerator-should-ask-before-returning-a-result.pdf) · [TeX](core/when-an-accelerator-should-ask-before-returning-a-result.tex) | Simultaneous scalar changes can defeat feedback. For balanced queries, derive serialized service within one packet even against arbitrary interaction. |
| 67. [A single test for storage, prefetch and response time](core/a-single-test-for-storage-prefetch-and-response-time.pdf) · [TeX](core/a-single-test-for-storage-prefetch-and-response-time.tex) | Obtain a compiler plan from a common field and alternative refinements. Arbitrary dialogue cannot improve the deadline. A shared broadcast reverses that conclusion. |
| 68. [Which activation test changes a window packet?](core/which-activation-test-changes-a-window-packet.pdf) · [TeX](core/which-activation-test-changes-a-window-packet.tex) | Derive the exact alphabet of overlapping reductions with a side reader. Balanced one-bit tests can require different numbers of packets. |
| 69. [What does a scale cost at fixed output error?](core/what-a-scale-costs-at-fixed-output-error.pdf) · [TeX](core/what-a-scale-costs-at-fixed-output-error.tex) | Derive the minimum number of legal responses along a direction of ambiguity. A hidden scale changes the packet even when the arithmetic fits. See the [scale test](supporting/when-scaling-attains-the-independent-set-bound.pdf). |
| 70. [When a range test removes the scale field](core/when-a-range-test-removes-the-scale-field.pdf) · [TeX](core/when-a-range-test-removes-the-scale-field.tex) | Choose the quantizer before counting answers. Derive which error envelopes fit a slot and when no coordinatewise map can match a block decision. |
| 71. [When normalization forces replay](core/when-normalization-forces-replay.pdf) · [TeX](core/when-normalization-forces-replay.tex) | A change of mean selects the visible group at a rounded RGB output. Derive when to store parities and when to spill compressed rows under adaptive reads. |
| 72. [When the last projection needs the early channels](core/when-the-last-projection-needs-the-early-channels.pdf) · [TeX](core/when-the-last-projection-needs-the-early-channels.tex) | A two-continuation test through trained normalization, SiLU, convolution and final rounding. A storage lower bound survives without a common group request. |
| 73. [How many replay plans does a decoder need?](core/how-many-replay-plans-does-a-decoder-need.pdf) · [TeX](core/how-many-replay-plans-does-a-decoder-need.tex) | A bound for arbitrary first-pass order and adaptive replay. When one future exposes an entire row, the number of replay programs sets the crossover with direct spill. |
| 74. [Checkpoint placement across residual normalizers](core/checkpoint-placement-across-residual-normalizers.pdf) · [TeX](core/checkpoint-placement-across-residual-normalizers.tex) | A clipped neighborhood bound and an optimal whole-site recomputation schedule. A residual bypass makes the value of compression depend on source reads. |
| 75. [How early group release changes regeneration](core/how-early-group-release-changes-regeneration.pdf) · [TeX](core/how-early-group-release-changes-regeneration.tex) | A bound for overlapping normalization groups and arbitrary partial sums per output. A narrow readout changes the final cuts. External reads and writes can replace work. |
| 76. [When four bits can include the scales](core/when-four-bits-can-include-the-scales.pdf) · [TeX](core/when-four-bits-can-include-the-scales.tex) | Exact widths for groups of E2M1 digits. The admissible scales and the read order determine whether metadata fits. Includes a sequential slot test and a priced restart directory. |
| 77. [When reuse substitutes for an activation codec](core/when-reuse-substitutes-for-an-activation-codec.pdf) · [TeX](core/when-reuse-substitutes-for-an-activation-codec.tex) | A delivery deadline prices cross-panel line reuse. The fixed FP4 code meets the stream deadline with seven retained lines even though it needs more transfers. |
| 78. [Which activation effects transfer to quantized weights?](core/which-activation-effects-transfer-to-quantized-weights.pdf) · [TeX](core/which-activation-effects-transfer-to-quantized-weights.tex) | A changing peak can transmit upstream drift through unchanged codes. Four inference paths separate width placement from the final response. |
| 79. [Why zero activation codes can still cost memory](core/why-zero-activation-codes-can-still-cost-memory.pdf) · [TeX](core/why-zero-activation-codes-can-still-cost-memory.tex) | A two-scale choice needs 768 earlier bits on a finite W8 example. A mixed Gram block and reachable thresholds explain the difference from input error. |
| 80. [Two activation scales on one integer dot product](core/two-activation-scales-on-one-integer-dot.pdf) · [TeX](core/two-activation-scales-on-one-integer-dot.tex) | A bounded ratio permits local A4 scales on one byte input. Early commitment changes both error and the prefix information needed by a common anchor. |
| 81. [Approximating a late activation rule](core/approximating-a-late-activation-rule.pdf) · [TeX](core/approximating-a-late-activation-rule.tex) | A bound for arbitrary early records and a 65-byte program quantify approximate reconstruction of ordered responses. |
| 82. [From output accuracy to one activation schedule](core/from-output-accuracy-to-an-activation-schedule.pdf) · [TeX](core/from-output-accuracy-to-an-activation-schedule.tex) | Derive the packet alphabet, then one acquisition schedule attaining all storage cuts. Unequal widths can defeat simultaneous attainment. |
| 83. [When can late address control replace early information?](core/when-late-address-control-replaces-early-information.pdf) · [TeX](core/when-late-address-control-replaces-early-information.tex) | Compile the read choices and code, or return an overloaded packet set that rules out the early memory optimum. |
| 84. [Compiling activation storage through a late choice](core/compiling-activation-storage-through-a-late-choice.pdf) · [TeX](core/compiling-activation-storage-through-a-late-choice.tex) | Derive one program that fits all producer prefixes and price the replies required even with adaptive addresses. |
| 85. [Memory across unfinished convolution windows](core/memory-across-unfinished-convolution-windows.pdf) · [TeX](core/memory-across-unfinished-convolution-windows.tex) | Convert possible late scales and a rounded matrix output to an order-independent bit bound. Then test when a replayable source changes the result. |
| 86. [When source order can replace memory traffic](core/when-source-order-can-replace-memory-traffic.pdf) · [TeX](core/when-source-order-can-replace-memory-traffic.tex) | Match auxiliary transfers to the number of selectable rows. Compare a raster with a packed boundary stack and locate the surviving records in a graph. |
| 87. [When both ends constrain spatial order](core/when-both-ends-constrain-spatial-order.pdf) · [TeX](core/when-both-ends-constrain-spatial-order.tex) | Derive the optimal growth rate with two bounded orders. Count deferred answers separately from unfinished windows, even if ordinary early inputs give constant packets. |
| 88. [Two dense filters with different memory requirements](core/two-dense-filters-with-different-memory-requirements.pdf) · [TeX](core/two-dense-filters-with-different-memory-requirements.tex) | Separate optimal traffic at identical tap ranks, degrees, channel histograms and widths. Recover the obstruction by adding a reader of the discarded residue. |
| 89. [The distance between activation scales](core/the-distance-between-activation-scales.pdf) · [TeX](core/the-distance-between-activation-scales.tex) | A prediction on TAESD survives the skip and ReLU. At fixed arithmetic even two possible scales can require different stores depending on their spacing. |
| 90. [Paying for adaptive replays of spatial inputs](core/paying-for-adaptive-replays-of-spatial-inputs.pdf) · [TeX](core/paying-for-adaptive-replays-of-spatial-inputs.tex) | Recover the two-endpoint growth law even with arbitrary repeated queries. Use several continuations to bound a single execution and disjoint directed paths to charge many intervals. |
| 91. [What an identity path keeps live](core/what-an-identity-path-keeps-live.pdf) · [TeX](core/what-an-identity-path-keeps-live.tex) | A single common input can force storage through the skip while the main branch delays delivery. Bound the full residual block and price actual rereads. |
| 92. [Two read widths for one activation](core/two-read-widths-for-one-activation.pdf) · [TeX](core/two-read-widths-for-one-activation.tex) | Derive a record from several required responses. For four BF16 lanes the shortest tap field uses 20 bits and requires 42 further bits for exact reconstruction. |
| 93. [When a narrow tap changes line service](core/when-a-narrow-tap-changes-line-service.pdf) · [TeX](core/when-a-narrow-tap-changes-line-service.tex) | Derive the two nondominated record widths. Select by reads left after reuse and verify when packing can affect a binding port. |
| 94. [Directional communication for a matrix product](core/directional-communication-for-a-matrix-product.pdf) · [TeX](core/directional-communication-for-a-matrix-product.tex) | Allow arbitrary dialogue between the owners of the two operands. Price both directions for exact finite inputs and give the sharp leading tradeoff for uniform numerical error. |
| 95. [Observable interactions across an accelerator cut](core/observable-interactions-across-an-accelerator-cut.pdf) · [TeX](core/observable-interactions-across-an-accelerator-cut.tex) | A mixed derivative of the final result bounds arbitrary binary protocols. Recover the matrix law and determine the leading cost for every placement of one attention row. |
| 96. [Placing a shared source before spatial pooling](core/placing-a-shared-source-before-spatial-pooling.pdf) · [TeX](core/placing-a-shared-source-before-spatial-pooling.tex) | A prediction on a trained context module survives shared inputs, LayerNorm, ReLU and addition. Compare two layouts at finite error over a full input box. |
| 97. [Which positions to aggregate before transmission](core/which-positions-to-aggregate-before-transmission.pdf) · [TeX](core/which-positions-to-aggregate-before-transmission.tex) | Derive the optimum extra communication of softmax pooling with two required linear reads. Compute both the messages and a matching rank certificate from the graph. |
| 98. [What does a global reduction add after fusion?](core/communication-after-a-global-reduction-is-fused.pdf) · [TeX](core/communication-after-a-global-reduction-is-fused.tex) | Project away the directions already visible pointwise. Match the remaining communication for normalization and exponential pooling even when only their final combinations are observed. |
| 99. [When the projection already pays for the update](core/when-the-projection-already-pays-for-the-update.pdf) · [TeX](core/when-the-projection-already-pays-for-the-update.tex) | Anchors remove a low-dimensional spatial update. A held-out expansion attains the exact finite transfer minimum with or without global context. |
| 100. [What a second exchange saves at fixed output owners](core/what-a-second-exchange-saves-at-fixed-output-owners.pdf) · [TeX](core/what-a-second-exchange-saves-at-fixed-output-owners.tex) | Stack responses to queries unknown at send time. Match the simultaneous rate for learned context and reduce 64 transfers to at most 34 at exact BF16 on a restricted family. |
| 101. [How many corrections must wait for activation rounding?](core/how-many-corrections-must-wait-for-activation-rounding.pdf) · [TeX](core/how-many-corrections-must-wait-for-activation-rounding.tex) | Derive the exact trade between fixed spatial routes and adaptive corrections after any early prediction. Positive prices miss feasible designs under hard capacities. |
| 102. [When a late bias frees matrix issue slots](core/when-a-late-bias-frees-matrix-issue-slots.pdf) · [TeX](core/when-a-late-bias-frees-matrix-issue-slots.tex) | A two-product schedule prices the early queue, vector rate and ordinary bias implementation. Saturation breaks the rewrite. |
| 103. [Sharing a late correction despite arbitrary early guesses](core/sharing-a-late-correction-despite-arbitrary-early-guesses.pdf) · [TeX](core/sharing-a-late-correction-despite-arbitrary-early-guesses.tex) | A concentration bound certifies the exact worst-case coverage curve even with reassignment. Compare saturation repair against a freely reordered compiler and free retargeting. |
| 104. [How many bits must survive a graph cut?](core/how-many-bits-must-survive-a-graph-cut.pdf) · [TeX](core/how-many-bits-must-survive-a-graph-cut.tex) | A finite query test gives the exact leading width for a Lipschitz definable graph. All widths are attainable together on streams and on trees without feedback across the priced cut. |
| 105. [Speculating on the scale of a matrix input](core/speculating-on-the-scale-of-a-matrix-input.pdf) · [TeX](core/speculating-on-the-scale-of-a-matrix-input.tex) | A grouped decision gives an exact correction curve. For dynamic INT4 the scale grouping changes the cost of repair even at identical minimum information. Derive the metadata cost beside an early result. |
| 106. [How much work can precede a dynamic activation scale?](core/moving-matrix-issues-before-an-activation-scale.pdf) · [TeX](core/moving-matrix-issues-before-an-activation-scale.tex) | Derive the exact early and late issue budgets for four INT4 conversions. One partial product can serve all outcomes. Compare the same shape against direct predictions and a busy producer. |
| 107. [When does a weight refill need an address?](core/when-a-weight-refill-needs-an-address.pdf) · [TeX](core/when-a-weight-refill-needs-an-address.tex) | A sharp deadline trades early issue slots and live predictions against refill destinations. Price a longer ordinary load and identify when software already suffices. |
| 108. [What remains after all output panels?](core/what-remains-after-all-output-panels.pdf) · [TeX](core/what-remains-after-all-output-panels.tex) | Derive the cold projection optimum with ordinary preload, arbitrary panel order and repeated weight loads. A one-panel advantage can vanish or dilute as the output grows. |
| 109. [When double buffering eliminates the value of scale speculation](core/when-double-buffering-eliminates-scale-speculation.pdf) · [TeX](core/when-double-buffering-eliminates-scale-speculation.tex) | A continuous two-bank schedule with no early products reaches the last required slab bound. Use it to reject extra addressing under overlap. |

The first two notes define what the decision requires and what the encoder
can compute. Steps 3–5 isolate memory, order and precision. Step 6 optimizes
the entire persistent state for two specific families. Step 7 examines
a different class with multiple disclosures and nonlinear receivers.
Step 8 charges the controller for computing the choice from the stream.
Step 9 allows a retained sum to compensate for differences in the choice.
Step 10 tests whether several keys can consistently share a counter when
the key is supplied at the start. This changes the input schedule of step 9.
Step 11 puts the sum inside a monotone function and distinguishes
compatibility at one cut from a summary that survives every update.
Step 12 allows several coordinates to accumulate together and studies
which linear combinations a restricted certificate must preserve.
Step 13 conditions those directions on earlier reductions. Compare
[cyclic schedules](supporting/memory-under-cyclic-reductions.pdf) when the
number of visits grows with the input length.
Step 14 permits a changing margin for quadratic scores and includes squares.
Step 15 tests which of those ideas extend to mixed graphs with vector inputs.
Step 16 asks whether that answer arrives in time and what issuing the chosen action requires.
Step 17 combines complete programs across graphs. Its two-resource bound
requires separate evidence that the program choices are achievable.
Step 18 derives such programs in a restricted class. Step 19 applies the
logic to a proposed storage path for mixed-precision results.
Step 20 checks when the required positions can be represented by one mask
and derives alternatives when a return to higher precision breaks cancellation.
Step 21 derives a state requirement from overlapping sums even when the
encoder can choose any deterministic rounding rule.
Step 22 replaces that sum contract with a final product test on a different
graph and prices the state needed to extract the gate before narrowing.
Step 23 follows shared gains through a matrix contraction and compares two
changes at a common output under a squared-error criterion.
Step 24 replaces free policies with a rule based on live residual sums.
It tests the rule at a pointwise projection and a spatial convolution.
Step 25 separates choosing a common basis before the gain is known
from paying for factors at a particular graph cut.
Step 26 charges the matrix rows needed to disclose those gains and
distinguishes a completed numerator from a known normalized output.
Step 27 uses the cost of retaining unmatched activation groups to derive
how many different early choices a device must support.
Step 28 replaces a prescribed handoff by two final outputs with a
common deadline. One branch forces reads needed by the other.
Step 29 allows the unread coordinates to depend on the input. Collective
uncertainty bounds how many can remain while future responses determine
which distinctions the device must preserve.
Step 30 gives a joint test for the two records and two transfers once
the cut is known. The finite-alphabet result needs independent blocks.
Step 31 derives the possible winners from the rank of early observations
and identifies when one more comparison saves service.
Step 32 tests the final output under unresolved branches. The code
length depends on which channels exhaust their tolerances together.
Step 33 restricts that calculation to attainable ambiguous inputs
and gives a scalar approximation when the sign is unavailable.
The [SANA check](supporting/service-value-of-recomputable-data.pdf)
shows why a resident multiplier does not justify such a signal and
separates the two ways faster memory can improve a schedule.
The [conditioning audit](supporting/shared-source-of-attention-refinements.pdf)
checks the independence premise of steps 35 and 36 against the source
of the value projections in image and video generators.
A bit bound alone does not establish a cycle saving.

## Supporting

Open one group when a specific assumption or design choice changes.

- [When do streaming bounds change?](supporting/README.md#streaming-memory)
- [Which distinctions must survive a graph branch?](supporting/README.md#shared-data-and-late-decisions)
- [How does the receiving operation change the error?](supporting/README.md#error-propagation)
- [When can a precision choice be delayed?](supporting/README.md#precision-and-storage)
- [How many graphs preserve a resource requirement?](supporting/graphs-preserving-resource-requirements.pdf)
- [Does a theoretical difference affect the hardware decision?](supporting/README.md#hardware-comparisons)

The [supporting index](supporting/README.md) groups derivations by question
and explains when each is useful.

## Others

The [reference catalogue](others/README.md) groups specialized analyses,
counterexamples and workload studies by topic. Each topic links to the
sources, PDFs and available evidence.

## Build and reuse

From this directory, use Make with latexmk and pdflatex.

```sh
make core/decision-memory-across-cuts.pdf
make supporting/activation-error-direction.pdf
make others/methodology/generative-workload-scope.pdf
```

Run `make` to build all notes. `make clean` removes the generated PDFs and
the temporary files under `build/`. Run `make` again to restore the PDFs.

Keep each derivation with its assumptions, citations and scope. Link measurements
to the exact report used. Place a new note in Core only when the main argument
depends on it. Use Supporting for reusable results that change a design choice
or a bound across cases. Use Others for narrower cases and workload records.
