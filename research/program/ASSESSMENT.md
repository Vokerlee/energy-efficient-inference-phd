# Dissertation assessment

[Map](README.md) · [Grouped findings](SERIES.md) · [Current task](PLAN.md)

These are cumulative answers, not the most recent local observations.
Reviewed-through markers record which history was considered. Advancing a
marker certifies a review, not a stronger result. Change an answer only when
its claim, evidence, scope or remaining objection changes. Novelty is not
established by the existence of a derivation.

For a comparable review use the [assessment skill](../../.agents/skills/phd-assess/SKILL.md).
Its fifteen criteria include literature synthesis and methodology. Scores
are reported in the conversation unless saving is explicitly requested.

## V1

**Answer.** Partial. Shared inputs restrict route choices and can yield
an exact error floor. Downstream paths can test whole schedule menus.
With a late choice of matrix row, overlap and final accuracy determine
a lower bound on stored words even with arbitrary coding and adaptive
access. Matching constructions show when storage can exceed the source
by a polynomial factor under fixed read limits. For a dense panel,
[exact traffic](../results.md#matrix-panel-traffic) links arithmetic
order to which operand should stay near the array.

**Basis.** [Limited reconstruction](../results.md#limited-reconstruction),
[final completion](../results.md#final-completion),
[shared producer](../results.md#shared-matrix-producer),
[finite codes](../results.md#finite-activation-codes),
[score test](../results.md#score-observations),
[routing law](../results.md#routing-and-retention),
[read obligation](../results.md#collective-error),
[successive cuts](../../notes/core/decision-memory-across-cuts.tex)
and [grouped findings](SERIES.md#information).

**Missing.** Derive effective read or computation limits for a physical
graph. The access bound can become weak with wide vector ports or a
statically known selection. Full source access leaves arithmetic time
unpriced.

**Reviewed through.** [V1-033](history/V1.md#v1-033).

## V2

**Answer.** Partial. Reader information constrains feedback, order
and prefetch. Rank favors full spatial outputs or mixed sums for late
row choice. With streamed inputs the last opening forces overlap.
A dense group admits an exact peak under fixed releases.

**Basis.** [Opening sums](../results.md#opening-shared-projections),
[arithmetic](../results.md#arithmetic-recovery),
[prefetch](../results.md#feedback-and-prefetch),
[feedback](../results.md#precision-feedback),
[finite codes](../results.md#finite-activation-codes),
[score constraints](../results.md#score-observations),
[collective error](../results.md#collective-error),
[deadline](../results.md#one-output-deadline),
[order](../results.md#precision-and-issue-order),
[schedule](../results.md#reading-before-release),
[rank](../../notes/core/rank-and-row-crossover.tex),
[placement](../../notes/core/safe-correction-before-matrix-readers.tex),
[interaction](../../notes/core/observations-and-correction-modes.tex),
[gate](../../notes/core/precision-placement-for-gated-tensors.tex),
[sums](../../notes/core/state-for-shared-reductions.tex),
[fallback](../../notes/core/precision-fallback-on-graphs.tex),
[family](../../notes/core/price-of-generality.tex),
[design](derivations/graph-to-precision-design.md) and
[joint condition](COMPOSITION.md#joint-continuation-condition).

**Missing.** Validate finite arithmetic, trained graph inputs, final
distinctions and deadlines. Fixed weights can remove the rank bound.

**Reviewed through.** [V2-176](history/V2.md#v2-176).

## V3

**Answer.** Partial. The theory predicts conditional failures, including
late information, live exact readers and incompatible service windows.
Archive comparisons help reject assumptions. Reusing an archive to derive
a rule does not independently validate that rule on a new graph.

**Basis.** [Prediction and outcome](README.md#next-independent-test) and
[receiver and inverse limits](history/V3.md#v3-007).

The [frozen transfer test](../applications.md#temporal-projection)
supports local retention in the modeled video cuts. A causal fine
projection beats concurrent correction because neither input changes
the step. The transfer uses a different graph from the SDXL derivation.

**Missing.** A device decision that survives realistic weight switching
and input variation. This single clip provides no step changes or
native release times.

**Reviewed through.** [V3-008](history/V3.md#v3-008).

## V4

**Answer.** Partial. For independent candidate blocks, the receiver term
follows from single-user caching. The sender term follows from joint
storage. At matched leaf conditions these give the same placement.
The graph must supply the request partitions. For a maximum over scores
we derive an observation rank bound and an attainable early service
minimum. This comparison isolates a graph assumption. It does not settle
priority relative to decision trees. Earlier affine and live-origin
comparisons also constrain which mechanisms can be claimed.
[Quadratic complexity](../../literature/papers/2013-blaeser-quadratic-complexity.md)
explains the product reduction. Shared preparation adds a common
subspace constraint. A [finite proof](../results.md#late-activation-scale)
separately bounds adaptive weight reads and sizes a signed correction.

**Basis.** [Score proof](../results.md#score-observations),
[static caching](../../literature/papers/2016-wang-sequential-coding.md),
[closest comparisons](../../literature/README.md#closest-comparisons),
[segmented construction](history/V4.md#v4-018) and
[affine control](derivations/affine-baseline-equivalence.md).

**Missing.** Determine whether the graph-dependent service rule survives
a receiver that permits different routes at equal quality. Separate the
joint rule from established search bounds before claiming priority.

**Reviewed through.** [V4-021](history/V4.md#v4-021).

## V5

**Answer.** Partial. The resident SANA gate allows static reuse. A bank
can admit another schedule under a first-row deadline. A shiftable
reader seeing two events limits that gain to 4,608 model ticks.
Text conditioning gives another bypass. In LTX, a fixed prompt
cannot supply independent full-row refinement planes. Both LTX and
SANA allow regeneration from a shared caption given weights and time.
For [SDXL](../results.md#spatial-admission), ready GroupNorm channels
expose a Conv2 prefix. At fixed histogram, spatial overlap and weight
bounds can decide whether a signed correction admits extra batches.
[Two ordinary issues](../results.md#projection-service) can form that
same state. Local retention can make parallel arithmetic useful even
when a shared return port otherwise hides it.
[Video replay](../applications.md#temporal-projection) favors retaining
the ordinary result. The sample never needs both alternatives.

**Basis.** [Conditioning](../results.md#shared-conditioning),
[completion](../results.md#final-completion),
[recomputable data](../results.md#recomputable-data),
[service](SERIES.md#service), [family](SERIES.md#family),
[precision proposal](derivations/graph-to-precision-design.md)
and [compiler-only alternative](ARCHITECTURE.md#tests-that-could-change-the-design).

**Missing.** Compare expansion, lookup and selective recovery at equal
capacity and accuracy. Price weight reprogramming when retention is
limited, and remove redundant work after disclosure.

**Reviewed through.** [V5-010](history/V5.md#v5-010).
