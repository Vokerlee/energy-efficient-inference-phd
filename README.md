# Energy-Efficient Inference PhD

**[Dissertation map](research/program/README.md)** · [Current question and plan](research/program/PLAN.md) · [Findings and limits](research/program/SYNTHESIS.md)

Start with the plan. To see the current decision from a checkout, run
`python3 research/navigate.py`. Open the [research protocol](research/program/RESEARCH.md)
to choose the next question or the [storage protocol](research/program/STORAGE.md)
to record an answer.

### What can a compiler remove?

[Start with the argument and its strongest controls](research/program/derivations/early-matrix-work.md).
The current decision is to keep the early computation method
and withhold a hardware recommendation for this workload.

**Scope.** [The whole projection](notes/core/what-remains-after-all-output-panels.pdf)
can erase a local advantage. Under serialized weight loading
a 32-tick margin on one panel remains 32 ticks over ten panels.
With a short cold window both programs simply preload weights.
[Two weight banks](notes/core/when-double-buffering-eliminates-scale-speculation.pdf) can make ordinary
waiting optimal even for a longer window.

**The execution rule.** [A partial product](notes/core/moving-matrix-issues-before-an-activation-scale.pdf)
can save one issue under every scale when the last input tile
is at most a quarter full and four shifts remain possible.
[A MobileNetV2 check](research/applications.md#mobile-scale)
matches the delayed quantizer through the logits. A fully busy
producer removes the opportunity.
[One active tile](notes/core/when-a-weight-refill-needs-an-address.pdf) gives an exact deadline
test for adding refill destinations or preparing more results
in software.

**Dynamic quantization.** [Split the prediction](notes/core/speculating-on-the-scale-of-a-matrix-input.pdf)
across channels even if one scale will apply to all of them.
For four possible scales and a full row rank projection this can
remove a quarter of the worst-case adaptive terms. The same
speculation changes the side information needed with an early
product. No saving in cycles follows from the rank alone.

**The decision.** [A dependent exchange](notes/core/what-a-second-exchange-saves-at-fixed-output-owners.pdf)
can reduce 64 transfers to at most 34 at fixed input and output
owners on a specified BF16 family. A software schedule is sufficient.
For unrestricted real inputs the proof uses the set of possible
responses to an unknown query. [After a late rounding choice](notes/core/how-many-corrections-must-wait-for-activation-rounding.pdf)
the allowed number of fixed and adaptive corrections determines
which early matrix results can be completed.
[A service check](notes/core/when-a-late-bias-frees-matrix-issue-slots.pdf) shows why the time of the
reply and the vector throughput can change the decision.
[With saturation](notes/core/sharing-a-late-correction-despite-arbitrary-early-guesses.pdf), response classes predict
whether arbitrary early guesses can replace indexed corrections.
If bias changes can be hidden, grouping already matches the schedule.

**The general result.** [A finite set of queries](notes/core/how-many-bits-must-survive-a-graph-cut.pdf)
determines the leading number of bits for each interface in a
stream or tree with no feedback across that interface. All widths
can be attained together for Lipschitz definable outputs. This
prices information at high accuracy, leaving service to check.

**Why it happens.** [Matrix operands](notes/core/directional-communication-for-a-matrix-product.pdf)
and [fused outputs](notes/core/observable-interactions-across-an-accelerator-cut.pdf)
admit communication bounds without a prescribed intermediate format.
[Two reads](notes/core/which-positions-to-aggregate-before-transmission.pdf)
can determine an optimal partition. [Fusion](notes/core/communication-after-a-global-reduction-is-fused.pdf)
can remove the extra price entirely.

**Evidence.** [A trained context](notes/core/placing-a-shared-source-before-spatial-pooling.pdf)
separates two layouts. [The next projection](notes/core/when-the-projection-already-pays-for-the-update.pdf)
absorbs the whole update in a mandatory channel exchange.
These comparisons have different output contracts.

### What must a spatial accelerator retain?

- **Result.** [The tighter endpoint](notes/core/when-both-ends-constrain-spatial-order.pdf)
  limits traffic savings. [Adaptive replay](notes/core/paying-for-adaptive-replays-of-spatial-inputs.pdf)
  can replace auxiliary storage at the same asymptotic transfer count.
- **Reason.** [Unfinished windows](notes/core/memory-across-unfinished-convolution-windows.pdf)
  can force many possible answers. [Matched dense filters](notes/core/two-dense-filters-with-different-memory-requirements.pdf)
  show why the nominal graph alone cannot set the price.
- **Evidence.** A [TAESD prediction](notes/core/the-distance-between-activation-scales.pdf)
  distinguishes two four-bit contracts at 68 KiB. A [replay program](research/applications.md#taesd-residual-output)
  preserves the unsigned contract with 1,418 extra vector visits.
- **Shared input.** [The whole residual block](notes/core/what-an-identity-path-keeps-live.pdf)
  rules out 84 KiB in one pass. A 128 KiB target remains open.
  [One code](notes/core/two-read-widths-for-one-activation.pdf) serves a 41-byte
  operand and a bitwise bypass in 125 bytes per site.
  [After window reuse](notes/core/when-a-narrow-tap-changes-line-service.pdf), both
  grouped codes need 578 local lines per 256 interior sites.

- **Decision.** Check [both neighbors](notes/supporting/two-orders-between-residual-normalizers.pdf)
  and [compiler options](research/program/derivations/producer-order-decision.md)
  before proposing hardware. An interface limit need not survive fusion.

### Related results

[From output accuracy to one schedule](notes/core/from-output-accuracy-to-an-activation-schedule.pdf)
starts with a final numerical requirement and returns a storage
profile and read assignment for an already live source.
The same assignment reaches the minimum at every cut under
the equal-alphabet condition.
[Late address control](notes/core/when-late-address-control-replaces-early-information.pdf)
identifies when a program can reach the same retained size even
if the numerical request arrives after encoding.
[Compiling the record](notes/core/compiling-activation-storage-through-a-late-choice.pdf)
also prices memory during production and the reply link.
[Placement](research/program/derivations/activation-record-placement.md)
shows when equal traffic still requires different ports.

[What survives the final convolution?](notes/core/when-the-last-projection-needs-the-early-channels.pdf)
A trained SDXL suffix can require more information than three
BF16 words per early site. [Replay control](notes/core/how-many-replay-plans-does-a-decoder-need.pdf)
extends the argument to changing visit orders on the specified
operator domain. [Regeneration](notes/core/checkpoint-placement-across-residual-normalizers.pdf)
prices a different option for two residual pairs when their
source is still available. [Early group release](notes/core/how-early-group-release-changes-regeneration.pdf)
bounds the work remaining after partial accumulation and overlap.

[When four bits can include the scales](notes/core/when-four-bits-can-include-the-scales.pdf)
derives a storage limit and two layouts at fixed FP4 values.
The [evidence](research/applications.md#e2m1-storage) uses SANA
activations, separately from the SDXL work bound.
[The same matrix reader](notes/core/when-reuse-substitutes-for-an-activation-codec.pdf) tests both
layouts. Retaining seven lines changes the timing decision.

[Activation precision after weight conversion](research/program/README.md#which-activation-result-must-survive)
links [the numerical interaction](research/results.md#activation-effects-with-quantized-weights)
to a [two-scale integer input](research/results.md#early-activation-conversion)
and bounds [approximate reproduction](research/results.md#distortion-under-limited-early-memory)
under a fixed memory budget.

[From RGB output to a memory decision](notes/core/when-normalization-forces-replay.pdf)
derives a choice between storing a compressed copy and reading
whole input vectors again. The decision changes with the transfer
granule. It uses a constructed decoder on an archived graph.

[One design decision from the graph](notes/core/a-single-test-for-storage-prefetch-and-response-time.pdf)
connects the required numerical distinctions to a deadline. Its test
returns the early transfer, retained bits and late response, or rules
out the interface even with arbitrary coding and interaction.

[What a read port buys](notes/core/which-reads-can-save-a-discarded-matrix-result.pdf) gives an exact
compiler test when each input fills one word. It explains when
adaptive reads cannot beat static scheduling and why the conclusion
changes for narrower inputs.

[Result storage and advance information](notes/core/when-one-result-slot-replaces-advance-information.pdf)
derive when a controller can match an informed schedule. One extra
slot can change whether future input flags are needed at all.

[What graph sharing buys](notes/core/how-a-shared-input-limits-precision-exceptions.pdf) gives a
fixed-weight example where eight separately necessary precautions
cannot all be necessary on the same input. It prices the observation
needed to choose before the dot. Start with the
[decision and its limits](research/program/SYNTHESIS.md#which-costs-can-share-a-budget).
[Testing the trained bank](research/applications.md#trained-filter-control)
eliminates this particular need for adaptation on the selected LTX layer.

[Window-dependent quantization](notes/core/window-dependent-quantization-and-minimal-filtering.pdf) gives the exact
product count for overlapping receivers on a common transform grid.
The [replay](research/applications.md#window-code-check) separates
the arithmetic result from the cost of a narrow matrix port.
[Exact digit counts](notes/core/exact-filtering-at-a-fixed-operand-width.pdf) show why the comparison
with direct filtering can reverse between image and video stencils.
[A bounded return path](notes/core/a-four-destination-inverse-for-volume-filtering.pdf) reduces peak update
demand and gives a full schedule with a buffered spatial control.
[Window labels and accumulator layouts](notes/core/what-a-window-code-must-tell-the-accumulator.pdf)
determine when that service is possible under dynamic quantization.
[A compiler control](notes/core/when-resident-panels-replace-a-return-queue.pdf) gives the least pending
payload under the stated two-panel overwrite rule.

[Five cuts for a local memory interface](notes/core/five-cuts-for-a-local-memory-interface.pdf)
derives all feasible storage splits from a graph schedule. The same
bounds choose one device across independent execution menus.
[Which activation bytes determine capacity?](notes/core/which-activation-bytes-determine-capacity.pdf)
locates the records where a change of encoding affects that choice.
[Early information](notes/core/causal-storage-and-the-price-of-early-information.pdf) prices what the controller
must know before a graph branch.

[Two instants determine storage and copy cost](notes/core/two-instants-determine-storage-and-copy-cost.pdf)
derives a placement algorithm for arbitrary production and final read
orders across a shared event. It also shows when transfers in both
directions are unavoidable.

[Two cuts of an expansion and contraction](notes/core/two-cuts-for-an-expansion-and-contraction.pdf)
connect the graph to a concrete choice among compact records, fixed
placement, local copies and changing the role of empty sectors.

[Which slots must actually change role?](notes/core/which-live-values-force-a-bank-change.pdf)
derives a hardware choice from the identities of surviving values.
Equal pressure at every step can still give different answers.

[Compiling a graph with one global dependency](notes/core/one-global-dependency-and-many-local-graphs.pdf)
connects matrix and vector dependencies, recomputation and the amount
of storage that has to change role. Its worked example varies the
statistic inputs while keeping matrix dimensions fixed.

[How much local memory must change role?](notes/core/how-much-local-memory-must-change-role.pdf)
derives a threshold against the best fixed division of input and sum storage.
The answer changes with the cost of loading weights.
[Arbitrary row order](notes/core/graph-release-and-the-price-of-retention.pdf)
tests whether the conflict survives compiler retiling.
[Overlap](notes/core/bank-choice-with-overlapping-transfers.pdf)
derives a bank budget for avoiding transfer stalls on both sides of a
vector dependency.

The [panel scheduling proof](notes/core/weight-programming-and-accumulator-spills.pdf) gives the minimum
partial-sum traffic at a fixed budget of weight loads. It shows when
the numerical contract changes the cheaper schedule.
The [streaming bound](notes/core/memory-while-opening-shared-projections.pdf)
accounts for keeping inputs until every output can start.
The [joint test](notes/core/choosing-which-operand-to-retain.pdf)
asks which operand to retain across a nonlinear chain.
The [compiler control](notes/supporting/when-staged-reads-match-a-direct-route.pdf)
replaces direct operand reads with bank-aware copies under explicit timing conditions.
[Precision by producer order](notes/core/precision-by-producer-order.pdf)
connects the final error allowance to which group should be emitted last.
The [gate comparison](notes/supporting/when-a-gate-changes-the-precision-choice.pdf)
asks when a runtime choice improves on a static one.

Which hardware capabilities does a family of graphs need? Start with
[family cost](notes/core/price-of-generality.pdf) and [program construction](research/program/derivations/graph-to-precision-design.md).
Then follow [steps 20–33](notes/README.md#core) from coordinated rounding to
the [choice of observations and corrections](notes/core/observations-and-correction-modes.pdf).
The [placement test](notes/core/safe-correction-before-matrix-readers.pdf)
shows why the same correction can be safe before a matrix product and
harmful before a padded convolution. The
[rank and storage test](notes/core/rank-and-row-crossover.pdf) asks how
many directions must survive until a vector operation resolves and
whether the saved bits can pay for them. The
[read-order bound](notes/core/reading-before-release.pdf) derives which
directions can be released and how many matrix rows must stay live.
[Precision and issue order](notes/core/precision-and-issue-order.pdf)
derives a case in which every fixed order needs more memory than a
choice driven by the current activation formats.
The [deadline test](notes/core/deadline-and-precision-order.pdf)
derives the conflict from two outputs sharing one input and shows
how a row-wise schedule can avoid it when the graph changes.
The [collective error test](notes/core/collective-error-and-unread-inputs.pdf)
shows why a conflict can persist when each contribution is below tolerance
and how moving an operation across the interface can resolve it.
The [routing test](notes/core/routing-and-retained-activations.pdf) chooses how much of
a future branch to resolve before transferring activations. Partial
selection can be the only way to meet both deadlines.
The [score test](notes/core/score-observations-and-placement.pdf)
derives which early choices an actual maximum over linear scores permits.
The [finite code bound](notes/core/finite-activation-codes-at-branch-boundaries.pdf)
determines how the final tensor changes the price of omitting a branch bit.
The [shared producer test](notes/core/shared-producer-and-branch-information.pdf)
uses the matrix rows to choose between recovering a sign and approximating
its effect on the output.
The [SANA application check](research/results.md#recomputable-data)
finds an available gate and a different constraint on the service of
spatial boundaries.
The [final-time comparison](notes/core/end-to-end-value-of-early-results.pdf)
determines when earlier data can help after both compilers choose their
best plan and how much an unrealizable graph can inflate the advantage.
The [precision feedback rule](notes/core/feedback-and-activation-precision.pdf)
derives which groups of activations to refine at runtime from the joint
needs of their readers. A short request for extra data can save time.
The [placement bound](notes/core/precision-feedback-under-compiler-placement.pdf)
allows a compiler to move operations and prefetch coded mixtures. It
identifies the transfer windows in which earlier feedback can help.
The [text-conditioning check](research/results.md#shared-conditioning)
shows how a common prompt limits independent refinements across layers.
The remaining choice depends on what it costs to regenerate them.
The [limited reconstruction bound](notes/core/storage-under-limited-reconstruction.pdf)
shows when a short read window requires more stored state than the
source itself. The result depends on overlap between possible matrix
rows and the error allowed after the vector operation.
With [full operand access](notes/core/reconstruction-with-full-operand-access.pdf)
the remaining arithmetic can still force storage. A complete spatial
output and a late choice of one matrix row favor different records.
A [streaming projection](notes/core/shared-preprocessing-and-late-scales.pdf)
turns this choice into an integer design. A late activation scale can
be handled by revisiting weight panels or accumulating a narrow correction.
The comparison proves a storage limit and leaves device timing open.
For [overlapping windows](notes/supporting/spatial-admission-before-scale-selection.pdf),
the same histogram can lead to different storage decisions. The graph
determines which rows each early threshold crossing resolves.
The [serial control](notes/supporting/when-a-second-projection-pays.pdf)
forms the same compact state on one matrix unit. Local accumulation
determines when parallel arithmetic can shorten a finite pass.
In the [two-frame video test](research/applications.md#temporal-projection),
local sums improved modeled completion. The second projection was
unnecessary for the observed scales.

After a break, run `python3 -B research/navigate.py --resume` or use the
[phd-resume skill](.agents/skills/phd-resume/SKILL.md). Both start from
the active question and its latest decision, including the condition for
reopening it.

**When can an accelerator discard part of a tensor and still make a safe,
useful decision later?**

Consider a matrix multiplication in a neural network. An accelerator can
reduce the precision of its input activations to move fewer bytes. Once it
discards the original values, it may lose the information needed to tell
whether the error will matter after a residual addition or normalization.

This research studies which information must survive, how much work it
takes to obtain it, and whether it arrives in time to change an accelerator
decision. The main applications are matrix multiplication and convolution
in compute-intensive networks. At a fixed output tolerance, we ask whether the
change saves cycles, frees memory or reduces energy use.

**[Follow the research argument](research/README.md)** · [Results and assumptions](research/results.md) · [Limits](research/limitations.md) · [Connected experiments](research/applications.md)

## Current findings

[Derive a prediction from the output contract](research/foundations.md#from-an-output-contract-to-a-memory-prediction)
or [choose a memory bound](research/results.md#choosing-a-memory-bound) for a specific schedule.

To [compare hardware for a family of graphs](research/README.md#from-graphs-to-hardware),
separate the costs of one schedule from the resources needed across all
allowed schedules. A [two-resource bound](research/results.md#representative-graphs)
shows when a smaller collection of graphs can certify a design.

**Before using a memory bound**, check the [commitment deadline and wide path](research/results.md#commitment-and-fallback).
An action may be impossible even with the whole observed prefix. A controller
that can decide may still lack the data needed to execute the wide path.

The [evidence audit](research/applications.md#what-the-evidence-can-support)
shows which claims survive fixed controls. In one convolution replay,
a separate serialized input read costs 2,304 model ticks against only
1,176 available before observation.

<details>
<summary>Results by research question</summary>

- **Theory.** The first sixteen [core notes](notes/README.md#core) follow one decision
  through a tensor graph. The order of inputs and the receiving operation
  affect which errors still matter. In a [two-panel construction](research/results.md#optimal-memory),
  learning which output matters only after releasing the input can require
  as many bits as maintaining both decisions separately, up to a constant.
- **What can the next operation expose?** For a [matrix followed by a squared norm](research/results.md#moving-decision-boundaries),
  a past column in the span of the active block can share its counters.
  An orthogonal component needs a separate scalar at the decision precision.
  The same test distinguishes a normalized output compared with a new
  input from two outputs compared with each other.
- **Can the summary be updated?** For a [binary dot product followed by ReLU](research/results.md#monotone-receivers),
  one bit suffices at each cut with full access to the prefix. Updating
  from the previous state alone takes $\log_2 N+O(1)$ bits over $N$ inputs.
  For [one RMSNorm coordinate](research/results.md#normalization-context), learning
  the contribution of the other coordinates early saves at most a constant
  number of bits in the worst case.
- **Which combinations matter?** For [two accumulating rows](research/results.md#decision-directions),
  a threshold on their difference can require one counter. Certifying
  the same answer using independent coordinate intervals can require two.
  A contrast interval recovers the first bound. With [cyclic input groups](research/results.md#cyclic-reductions),
  the number of visits can change the leading cost at fixed input volume.
  For a fixed number of [complete reductions](research/results.md#conditional-order),
  conditional dimensions also give a rule for choosing their order.
  A [shrinking tolerance](research/results.md#resolution-between-visits) can
  erase the growing memory advantage of longer visits.
  For [one residual test after a sum of products](research/results.md#one-residual-test),
  the number of unfinished pairs determines how much extra information
  must survive as the tolerance shrinks.
  A [larger terminal error allowance](research/results.md#parallel-counts)
  can let two independent counts share one full counter.
  For [general quadratic interactions](research/results.md#quadratic-decisions),
  two orders can have the same rank at every cut and different leading
  memory costs. An extra scalar may survive even when no new edge crosses a cut.
- **Which bit helps?** In a [finite four-panel test](research/applications.md#panel-hints),
  the best early hint changes when LayerNorm removes the common part
  of two channels. The same matrix feeds both comparisons.
- **Who computes the hint?** A common shift removed by normalization
  can still [select the branch](research/results.md#activation-dependent-routing)
  on a tie. What must be remembered depends on how far the branches can
  diverge after selection and on whether the comparison is already available.
- **Which output is required?** With [asymmetric branch updates](research/results.md#directed-margins),
  a joint summary can certify a threshold decision using less memory than
  separate summaries. Requiring the actual branch index removes this saving
  in the two-branch family. For several branches, [pairwise agreement](research/results.md#joint-compatibility)
  can hide a conflict that prevents sharing a counter across the group.
- **Application.** The [three accelerator comparisons](code/README.md)
  separate the value of a better decision, the cost of keeping data alive
  and the effect of a different layout. On the same ConvNeXt inputs, even
  perfect knowledge saves no modeled ticks at one issue rate and many at another.
  The tested low-cost observation missed the useful cases.
- **From a graph to a buffer.** In a [streamed convolution](research/applications.md#in-place-inverse),
  matrix issue order leaves time for a vector consumer to finish before
  reuse. The predicted reservation drops from 36 to 28 KiB for eight
  tiles if both stages can access the same slots on schedule.
- **Open question.** Can a controller obtain enough information during the
  existing input pass to beat the best eligible fixed mode and software
  control after paying for observation, storage and fallback? The timing
  comparisons so far use models. A device-level speedup remains unproven.

</details>

## Where to look

| Question | Start here |
|---|---|
| How does the argument fit together? | [Core reading order](notes/README.md#core) |
| What changes if an assumption fails? | [Supporting derivations](notes/supporting/README.md) |
| Is there a counterexample or a specialized case? | [Reference catalogue](notes/others/README.md) |
| Which measurements or models support an application? | [Experiments and their limits](code/README.md) |
| What does earlier work establish? | [Foundations and topic reviews](literature/README.md) · [Paper index](literature/README.md#paper-index) |
| Where is the analysis of numerical error in simulation? | [Matrix multiplication manuscript](publications/gemm-simulator-accuracy/README.md) · [All publications](publications/README.md) |

[How to add or revise a result](CONTRIBUTING.md) · [Find notes by experiment](research/evidence.md)

## Reproducing a repository snapshot

The submodule at `code/tensor-inference-experiments` records one revision of
the experiment code. For a particular result, follow the versioned report
linked from the note or [comparison](code/README.md).

Clone the repository with its submodules:

```sh
git clone --recurse-submodules https://github.com/Vokerlee/energy-efficient-inference-phd.git
```

For an existing checkout, or after checking out a historical revision:

```sh
git submodule update --init --recursive
```

## License

Unless otherwise noted, original written content and figures in this repository
are licensed under the [Creative Commons Attribution 4.0 International license
(CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE)
for the full license text.

Third-party materials retain their own licenses and are excluded from this grant.
