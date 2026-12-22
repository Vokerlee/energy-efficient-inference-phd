# What can we rely on?

[Argument](README.md) · [Plan](PLAN.md) · [History](PLAN.md#questions-for-the-defense)

For overall maturity use the [assessment](ASSESSMENT.md). For a series and
its stopping boundary use the [group conclusions](SERIES.md). The sections
below organize established relationships, not the next-task queue.

The [joint continuation condition](COMPOSITION.md) links receiver accuracy,
retained information and physical service through one causal witness.
Each section links a general claim to a proof or a specific comparison.
Stop at the first level that answers the question. Follow a link to
challenge a premise, recover a number or test a change of scope.

## Quality

**Conclusion.** [Collective error](../results.md#collective-error)
can force retention even for individually negligible terms. Shared signs
can make one sum sufficient. The [routing test](../results.md#routing-and-retention)
can force partial selection. For [finite codes](../results.md#finite-activation-codes)
the channels reaching their limits together determine how quickly
payload precision must grow when the selector is missing.
For a [shared input](../results.md#shared-matrix-producer), project
the output rows onto the score tie plane before applying this test.

**Basis.** [Error direction](../../notes/supporting/activation-error-direction.tex)
and [joint compatibility](../../notes/core/joint-compatibility-of-receiver-responses.tex)
govern which errors are safe.
The [width-assignment cover](ARCHITECTURE.md#minimum-early-descriptor-for-a-family-of-width-assignments)
bounds early mode count at fixed storage.
The [placement test](../../notes/core/safe-correction-before-matrix-readers.tex)
constructs a common safe projection and bounds its benefit.
[Late gains](../results.md#correction-budget) can require a full basis
for one output. Group bits replace rank exactly in a symmetric case.
A separate bound prices corrections with disclosed gains.
The [clamp-or-floor record](COMPOSITION.md#a-common-record-before-the-late-receiver-is-selected)
isolates the cost of late selection at equal early message sizes.
[Comparisons](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/guide/quality.md)
test receiver choice and decision timing.
The [late gate](COMPOSITION.md#which-early-projections-survive-a-late-vector-gate)
tests reductions before a matrix reader, including a BF16 collision.

**Limit.** These conditions do not select a global quantization threshold.
Revisit the test if a new reader, support or quality criterion changes which
histories may share a representation.

## Resources

**Conclusion.** [Shared reads](../results.md#reading-before-release)
can trade rank for live rows. [Formats](../results.md#precision-and-issue-order)
can determine issue. [Output deadlines](../results.md#one-output-deadline)
can force that choice even with free reordering of activations.
[Early data](../results.md#final-completion) can change the optimal
plan. Final savings depend on attainable downstream paths and free
slots after each release.

**Basis.** [In-place consumption](../../notes/supporting/reuse-between-matrix-and-vector-stages.tex)
gives the ordering test and the
[result-memory comparison](ARCHITECTURE.md#a-bounded-architectural-prediction)
gives a savings witness at matched deadlines.
The [Wan queue](history/V2.md#v2-011) can move a reservation
between ends of a link. The
[local inverse](ARCHITECTURE.md#when-a-local-inverse-changes-the-device-service-budget)
changes the feasible tile period. Its
[cold context condition](ARCHITECTURE.md#cold-starts-and-the-cost-of-changing-weight-contexts)
separates resident weights from weights selectable on issue.
The [shared-port join](COMPOSITION.md#a-star-with-a-shared-receive-port)
and [first-corner bound](ARCHITECTURE.md#when-a-delayed-result-can-share-an-inverse-bank-update)
show how competing edges fill a service window. The
[critical cut and calendar](SERVICE.md#a-critical-cut-must-fit-one-common-early-calendar)
price early state and slots together. The
[labeled return test](SERVICE.md#joint-deadline-and-buffer-test-for-held-returns)
distinguishes bypass, queue depth and a missed deadline.
The [remaining reader response bound](SERVICE.md#the-remaining-reader-response-determines-live-correction-state)
derives exact logical state at each cut.

**Limit.** Generalize to an architecture only after eliminating every legal
bypass or conditioning the claim on a fixed order. The proposed interface
needs a [comparison to compiler-only placement](ARCHITECTURE.md#tests-that-could-change-the-design).

## Family

**Conclusion.** When each graph has its own compiled plan, one device
must cover the largest of the graph-specific minima. Even two alternatives
per graph can make every graph necessary for an exact resource test.

**Basis.** The [selection proof](../../notes/supporting/graphs-preserving-resource-requirements.tex)
also bounds the number needed with transfer slack. [Transfer cases](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/guide/transfer.md)
show why reader obligations and input identity need checking across workloads.
A [causal restriction](METHODS.md#when-one-graph-can-represent-another-in-a-device-comparison)
can certify that one graph subsumes another before measuring their curves.
It must preserve numerical acceptance, output deadlines and physical
interface costs. Independent zero-padded groups supply a controlled case.
When one live prefix must support multiple late routes, the
[relocation bound](SERVICE.md#when-a-late-route-choice-forces-source-relocation)
gives a separate requirement. A shared written layout can
force moves even though a compiler knowing the route before
materialization could use the smaller device for either one.
The [score bound](../results.md#score-observations) prices the work
of narrowing the routes before that choice. One affine measurement can
guarantee the elimination of at most one candidate near a complete tie.

**Limit.** The size bound assumes known monotone costs. A structural restriction
supports only the family and interface it describes. The [open issue](history/V1.md#v1-003)
is how often such a restriction certifies an actual device choice.
