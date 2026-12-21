# What can we rely on?

[Argument](README.md) · [Plan](PLAN.md) · [History](PLAN.md#questions-for-the-defense)

The [joint continuation condition](COMPOSITION.md) links receiver accuracy,
retained information and physical service through one causal witness.
Each section links a general claim to a proof or a specific comparison.
Stop at the first level that answers the question. Follow a link to
challenge a premise, recover a number or test a change of scope.

## Quality

**Conclusion.** The receiving operation determines which errors must be
distinguished. Equal error norms at a matrix output can have different
effects after a projection. At a join, pairwise checks can miss a conflict
across the whole set of readers.

**Basis.** [Error direction](../../notes/supporting/activation-error-direction.tex)
and [joint compatibility](../../notes/core/joint-compatibility-of-receiver-responses.tex)
supply separate arguments.
The [width-assignment cover](ARCHITECTURE.md#minimum-early-descriptor-for-a-family-of-width-assignments)
makes this distinction constructive. It gives the minimum
early mode alphabet for a defined checkpoint capacity and
shows when the full assignment carries more information than
the writer needs.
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
after another legal lowering changes the last read.

**Basis.** [In-place consumption](../../notes/supporting/reuse-between-matrix-and-vector-stages.tex)
gives the ordering test. [Resource comparisons](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/guide/resources.md)
cover transformations, vector work and simultaneous storage. The
[result-memory comparison](ARCHITECTURE.md#a-bounded-architectural-prediction)
shows an exact savings witness at matched deadlines. The
[Wan queue example](history/V2.md#v2-011) shows how a reduction at
one end of a link can create an equally large reservation at the other.
The [local inverse](ARCHITECTURE.md#when-a-local-inverse-changes-the-device-service-budget)
changes the feasible tile period under a matched exact-output contract.
Its [cold context condition](ARCHITECTURE.md#cold-starts-and-the-cost-of-changing-weight-contexts)
shows why preloading weight bytes and making them selectable on each
issue are distinct capabilities.
The [shared-port join](COMPOSITION.md#a-star-with-a-shared-receive-port)
and [first-corner bound](ARCHITECTURE.md#when-a-delayed-result-can-share-an-inverse-bank-update)
show how competing edges fill a service window. An earlier slot or
one exact shared update can change feasibility. The
[K-packet test](SERVICE.md#when-processing-k-packets-early-shortens-the-late-path)
subtracts padding and unhidden work from early issue savings.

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
