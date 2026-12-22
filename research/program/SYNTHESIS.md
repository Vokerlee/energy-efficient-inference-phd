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

**Conclusion.** Equal error norms can have different downstream
effects. Pairwise tests can miss a conflict at a join. Even a safe
correction can remove no error at the final reader.

**Basis.** [Error direction](../../notes/supporting/activation-error-direction.tex)
and [joint compatibility](../../notes/core/joint-compatibility-of-receiver-responses.tex)
supply separate arguments.
The [width-assignment cover](ARCHITECTURE.md#minimum-early-descriptor-for-a-family-of-width-assignments)
gives the minimum early mode alphabet at a fixed checkpoint capacity.
The [placement test](../../notes/core/safe-correction-before-matrix-readers.tex)
constructs a common safe projection and bounds its benefit.
[Late gains](../results.md#correction-budget) can require a full basis
even for one output. In a symmetric case group bits replace rank exactly.
A separate storage bound tests ideal corrections with disclosed gains.
The [common clamp-or-floor record](COMPOSITION.md#a-common-record-before-the-late-receiver-is-selected)
shows the cost of a late receiver decision itself, even
when early operand messages have the same size. The [precision and receiver comparisons](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/guide/quality.md)
show how to test the receiving operation and the timing of the decision.
The [late gate](COMPOSITION.md#which-early-projections-survive-a-late-vector-gate)
adds a test for early reductions before a matrix receiver, including
a BF16 collision on a shared gate.

**Limit.** These conditions do not select a global quantization threshold.
Revisit the test if a new reader, support or quality criterion changes which
histories may share a representation.

## Resources

**Conclusion.** A decrease in products, bytes or state count does not by
itself imply earlier output. A storage lower bound for one order can fail
after another legal lowering changes the last read. A [shared stream](../results.md#reading-before-release)
can exchange correction directions for unfinished matrix rows.
When an input hides all residual futures, a fixed order is minimax.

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

**Limit.** The size bound assumes known monotone costs. A structural restriction
supports only the family and interface it describes. The [open issue](history/V1.md#v1-003)
is how often such a restriction certifies an actual device choice.
