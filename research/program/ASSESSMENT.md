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
[Switchable storage](../results.md#switchable-storage) gives two exact
regimes against all fixed splits with a mandatory plane handover.

**Basis.** [Limited reconstruction](../results.md#limited-reconstruction),
[final completion](../results.md#final-completion),
[shared producer](../results.md#shared-matrix-producer),
[finite codes](../results.md#finite-activation-codes),
[score test](../results.md#score-observations),
[routing law](../results.md#routing-and-retention),
[read obligation](../results.md#collective-error),
[successive cuts](../../notes/core/decision-memory-across-cuts.tex)
and [grouped findings](SERIES.md#information).

**Missing.** Derive the cut from graph dependencies or a physical
interface. A compiler may avoid a plane handover by changing the tile.
The blocking service bound does not imply a gain with hidden transfers.

**Reviewed through.** [V1-034](history/V1.md#v1-034).

## V2

**Answer.** Partial. Shared operands can force overlap. With
independent error boxes, [receiver constraints](../results.md#precision-by-producer-order)
select groups worth protecting. Producer order then determines
the cost and how much information is needed before release.

**Basis.** [Overlap](../results.md#opening-shared-projections),
[rank](../results.md#arithmetic-recovery),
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

**Reviewed through.** [V2-177](history/V2.md#v2-177).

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

[Independent issue search](../results.md#staged-operands) agrees on
367 small budgets. A staged copy matches direct operand deadlines
under two-bank and early-read conditions.

The [gate selector](../results.md#gate-dependent-choice) matches the
full bound in four SANA calls but passes both finite controls in one.
The group stays fixed within each sampled block.

**Missing.** A device decision that changes on genuinely reachable
inputs and improves the declared receiver over the best fixed choice.

**Reviewed through.** [V3-010](history/V3.md#v3-010).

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

[Split stores](../results.md#separate-store-prices) defeat a pooled budget and additive prices.

**Missing.** Determine whether the graph-dependent service rule survives
a receiver that permits different routes at equal quality. Separate the
joint rule from established search bounds before claiming priority.

**Reviewed through.** [V4-022](history/V4.md#v4-022).

## V5

**Answer.** Partial. The SANA gate allows static reuse. A shiftable
reader limits the first-row gain to 4,608 model ticks. SANA and LTX
allow regeneration from a shared caption given weights and time.
In [SDXL](../results.md#spatial-admission), partial GroupNorm readiness
and weight bounds affect correction admission. [Serial issue](../results.md#projection-service)
reproduces the state. [Video replay](../applications.md#temporal-projection)
needs no correction. [Shared storage](../results.md#operand-residency)
can protect a repeatedly read source in SANA. The joint input and
weight schedule bounds spill-free execution. A strong interleaved
control sharply limits the guaranteed margin for an operand route.

**Basis.** [Conditioning](../results.md#shared-conditioning),
[completion](../results.md#final-completion),
[recomputable data](../results.md#recomputable-data),
[service](SERIES.md#service), [family](SERIES.md#family),
[precision proposal](derivations/graph-to-precision-design.md)
and [compiler-only alternative](ARCHITECTURE.md#tests-that-could-change-the-design).

**Missing.** Price shared ports, ordinary vector copies and changes of
producer order at matched resources. Verify final accuracy when
changing codes.

**Reviewed through.** [V5-011](history/V5.md#v5-011).
