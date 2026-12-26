# Supporting notes

[Reading guide](../README.md#core) · [Specialized references](../others/README.md)

Choose one question. Each row gives the condition under which that derivation is useful.

## Streaming memory

**When do streaming bounds change?**

| Note | When to use it | Basis |
|---|---|---|
| [Local and streaming bounds](ordered-decisions-and-streaming-sums.pdf) · [TeX](ordered-decisions-and-streaming-sums.tex) | The number of updates grows, or an additive join replaces an ordered threshold. | Proof · bibliography |
| [Fixed histograms in a spatial stream](which-window-bounds-survive-a-fixed-histogram.pdf) · [TeX](which-window-bounds-survive-a-fixed-histogram.tex) | A global reduction couples sites. Check whether preserving every channel histogram leaves enough permutations and a common late completion. | Counting argument and trained coefficient premise |
| [Two orders between residual normalizers](two-orders-between-residual-normalizers.pdf) · [TeX](two-orders-between-residual-normalizers.tex) | A later reduction may reverse the ranking of two delivery orders. Account for the skip, the input replay and the reduction messages. | Two constructed programs at the same arithmetic per comparison |
| [Parallel counts with terminal tolerances](parallel-counting-and-tolerance.pdf) · [TeX](parallel-counting-and-tolerance.tex) | A known horizon and large coordinate tolerances allow several counts to share a counter. Check the power of the stream length and the integer boundary cases. | Proof · two-coordinate counterexample |
| [Timing of the normalization context](context-timing-and-normalized-reductions.pdf) · [TeX](context-timing-and-normalized-reductions.tex) | Separate the effect of knowing a parameter early from the effect of restricting its range. Compare a monotone test with one RMSNorm coordinate. | Proof · counterexample |
| [Cyclic input orders](memory-under-cyclic-reductions.pdf) · [TeX](memory-under-cyclic-reductions.tex) | Count the effect of repeatedly switching between groups at fixed input volume. A gated sum separates a completed group from a group with one return still possible. | Proof · counterexample |
| [Resolution and return frequency](resolution-and-return-frequency.pdf) · [TeX](resolution-and-return-frequency.tex) | Vary the margin and number of visits together when queries can expose displacements of the sum. Determine when grouping ceases to save a growing number of bits. | Proof · two-group example |
| [What can share the running counter?](memory-of-future-responses.pdf) · [TeX](memory-of-future-responses.tex) | A single residual test follows interacting scalar reductions. Count the effects of earlier inputs that cannot become an initial counter offset. | Proof · ordering law for sums of products |
| [Finite bounds for unfinished products](finite-memory-bounds-for-open-products.pdf) · [TeX](finite-memory-bounds-for-open-products.tex) | Check the ordering law without a response table. Compare the lower and upper bounds at a specified length and margin. | Direct construction · finite bounds |
| [A vector of integer sums](vector-accumulation-decision.pdf) · [TeX](vector-accumulation-decision.tex) | Several coordinates share one state and only one final decision matters. | Proof · bibliography |
| [Finite input grids](two-resolutions-of-matrix-decisions.pdf) · [TeX](two-resolutions-of-matrix-decisions.tex) | The input grid can limit the precision of linear coordinates and squared lengths at different scales. | Proof |
| [Cancellation across a cut](cancellation-at-a-stream-cut.pdf) · [TeX](cancellation-at-a-stream-cut.tex) | A partial product is already available and the remaining inputs can reinforce or cancel it. | Proof |

## Shared data and late decisions

**Which distinctions must survive a graph branch?**

| Note | When to use it | Basis |
|---|---|---|
| [Partial panel deadlines](partial-panel-deadlines.pdf) · [TeX](partial-panel-deadlines.tex) | A panel request arrives after a growing prefix. Compare the joint storage cost with how far the weakest relevant direction can move. | Proof · [quadratic panels](../core/optimal-memory-and-interaction-duration.pdf) |
| [Safe low-precision coverage](safe-admission-coverage.pdf) · [TeX](safe-admission-coverage.tex) | A wide fallback is always legal. Count how many safe narrow choices a storage limit preserves. | Proof |
| [A shared summary at a join](shared-decision-graph.pdf) · [TeX](shared-decision-graph.tex) | Two consumers share an activation and a nonlinear operation combines their results. | Proof |
| [Identical activation codes](finite-code-cells-and-receiver-ambiguity-20261218.pdf) · [TeX](finite-code-cells-and-receiver-ambiguity-20261218.tex) | Different originals produce one packet. Check whether the downstream operation still distinguishes them. | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-e4m3-cell-reachability/README.md) |
| [Training and inference](shared-activation-forward-backward.pdf) · [TeX](shared-activation-forward-backward.tex) | One stored activation feeds both the forward product and a later weight gradient. | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-shared-activation-late-gradient/README.md) |

## Error propagation

**How does the receiving operation change the error?**

| Note | When to use it | Basis |
|---|---|---|
| [What survives a normalized residual join?](what-survives-a-normalized-residual-join.pdf) · [TeX](what-survives-a-normalized-residual-join.tex) | A normalized branch and a pointwise shortcut reconverge. Derive which group shifts and spatial contrasts remain distinguishable at the sum. | Proof · SDXL dependency |
| [Direction of a matrix error](activation-error-direction.pdf) · [TeX](activation-error-direction.tex) | Equal input errors in norm lead to different output errors. Start with the Gram identity. | Analysis · references |
| [Bias and fluctuations](systematic-and-random-error-propagation.pdf) · [TeX](systematic-and-random-error-propagation.tex) | Separate mean drift, variance and dependence across operations. | Analysis · references |
| [Transfer of sensitivity estimates](sensitivity-profiles-and-error-laws-20261211.pdf) · [TeX](sensitivity-profiles-and-error-laws-20261211.tex) | A sensitivity measured under one error distribution is used for another. | Proof · bibliography |
| [Normalization](normalization-metric-information-20261211.pdf) · [TeX](normalization-metric-information-20261211.tex) | Two energies are known. Check whether a cross term is also required to bound the output discrepancy. | Proof · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-11-24-selective-reference.md) |

## Precision and storage

**When can a precision choice be delayed?**

| Note | When to use it | Basis |
|---|---|---|
| [Scaling and independent sets](when-scaling-attains-the-independent-set-bound.pdf) · [TeX](when-scaling-attains-the-independent-set-bound.tex) | Determine whether permitted scale ratios minimize an exact linear response alphabet and when a nonunit circuit prevents it. | Proof · comparison with lattice and tiling counts |
| [Spatial admission before scale selection](spatial-admission-before-scale-selection.pdf) · [TeX](spatial-admission-before-scale-selection.tex) | Translate threshold crossings into live convolution state. Check when known weights change the decision. | Proof · archived SDXL dependencies · analytical layouts |
| [Scale and resolution](scaling-range-and-resolution.pdf) · [TeX](scaling-range-and-resolution.tex) | Distinguish a change in numerical range from a change in spacing between representable values. | Analysis · references |
| [Later integer quantization](quantization-query-compatible-storage.pdf) · [TeX](quantization-query-compatible-storage.tex) | A BF16 value must support several possible future quantization scales. Check which scales are admissible. | Proof · bibliography |
| [Late mode or early layout](late-choice-and-layout-information.pdf) · [TeX](late-choice-and-layout-information.tex) | Separate the value of a later precision decision from the value of preparing data in a different layout. | Analysis |
| [Numerical and storage limits](dual-budget-and-spill.pdf) · [TeX](dual-budget-and-spill.tex) | An admissible representation can still cause a spill while a whole panel is live. | Analysis |

## Hardware comparisons

**Does a theoretical difference affect the hardware decision?**

| Note | When to use it | Basis |
|---|---|---|
| [Memory split and weight programs](memory-split-and-weight-programs.pdf) · [TeX](memory-split-and-weight-programs.tex) | Equal totals hide different completion costs. |
| [When does a gate change the precision choice?](when-a-gate-changes-the-precision-choice.pdf) · [TeX](when-a-gate-changes-the-precision-choice.tex) | Reduce a positive gate family to finite coverage and test whether a static choice suffices. | Proof · SANA gate replay · negative receiver result |
| [When staged reads match a direct operand route](when-staged-reads-match-a-direct-route.pdf) · [TeX](when-staged-reads-match-a-direct-route.tex) | Test whether bank-aware copies can reproduce a direct calendar with two earlier reads. | Proof · line ownership replay · late-release counterexample |
| [When does a second projection pay?](when-a-second-projection-pays.pdf) · [TeX](when-a-second-projection-pays.tex) | Test serial evaluation of the same state and identify when local accumulation exposes extra arithmetic. | Exact finite schedule · compiler control · SDXL resource assumptions |
| [Service value of recomputable data](service-value-of-recomputable-data.pdf) · [TeX](service-value-of-recomputable-data.tex) | Can retaining a spatial boundary change the best schedule even when the source remains available? | Conditional bound · SANA graph and deadline comparison |
| [Shared source of attention refinements](shared-source-of-attention-refinements.pdf) · [TeX](shared-source-of-attention-refinements.tex) | Can a fixed prompt supply independent refinements across layers? | Source bound and static alternatives · LTX-Video and SANA-Sprint |
| [Graphs that preserve resource requirements](graphs-preserving-resource-requirements.pdf) · [TeX](graphs-preserving-resource-requirements.tex) | Which graphs certify a family across memory capacities, with a stated allowance for extra transfers? | Tight bound · two-plan construction |
| [Fair comparison](fair-optimization-comparisons.pdf) · [TeX](fair-optimization-comparisons.tex) | Fix the output quality, resource budget and baseline before attributing a gain. | Analysis · references |
| [Winograd and im2col](winograd-im2col-hardware-comparison.pdf) · [TeX](winograd-im2col-hardware-comparison.tex) | Compare the same output region and include transforms, padding, reuse and buffering. | Analysis · references |
| [In-place vector consumption](reuse-between-matrix-and-vector-stages.pdf) · [TeX](reuse-between-matrix-and-vector-stages.tex) | Can a vector stage finish reading before a matrix schedule reopens the same working slots? | Proof · counterexample · [service comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/27ebdbf7f1b4c9c426695969ac8fc4b55ded8c0e/reports/statistics/2026-12-18-ltx-streamed-inverse-service/README.md) |
| [Feeding and retiring matrix work](convolution-lowering-feed-retirement-and-receiver-20261216.pdf) · [TeX](convolution-lowering-feed-retirement-and-receiver-20261216.tex) | Fewer products may shift the bottleneck to input delivery, output service or the vector stage. | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-12-04-winograd-reduction-and-output-cost.md) · [record 2](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-05-finite-window-feeder) · [record 3](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-16-lowbit-convolution-vector-contract) |
| [Comparing alternative encodings](paired-code-observations.pdf) · [TeX](paired-code-observations.tex) | Use the same input and decision when comparing the ambiguity of two convolution representations. | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-overlap-address-deadline) |
