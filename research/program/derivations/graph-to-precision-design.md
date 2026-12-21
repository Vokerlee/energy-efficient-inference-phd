# From mixed tensor graphs to a precision and storage decision

**Series.** [Family](../SERIES.md#family)

**Status.** A constructive result for a restricted program class and a
proposed architecture. Analytical predictions only. Publication priority
and practical benefit remain open.

**Basis.** The [family cost question](price-of-generality.md) starts with
programs for pairs. The [substitution proof](../../../notes/core/substitutions-from-graph-dependencies.pdf)
([source](../../../notes/core/substitutions-from-graph-dependencies.tex))
starts with local choices. The [precision design](../../../notes/core/precision-at-publication.pdf)
([source](../../../notes/core/precision-at-publication.tex)) derives a
specific hardware decision from what the graph can require at a write.

**Limit.** The first result assumes implication constraints and opposing
monotone demands in an explicit calendar. The second requires a valid
mandatory set of full-width positions. Neither assumes every tensor graph
has these properties.

## What the method generates

A hardware designer needs to know which choices can be made independently.
The compiler derives dependencies from the remaining readers, including
nonlinear vector operators, branches and joins. The hardware can change
where those dependencies arise through placement, group layout and the
time at which it exposes information. The two notes distinguish two
operations on sets that look similar but serve different purposes.

1. For a fixed graph, a choice to spend more memory can force other
   choices through shared formats or an exact reader. Trace those
   prerequisites for each choice. At a proposed capacity, combine all
   individually affordable choices. This union gives an optimistic bound on
   the service needed. It may overflow memory when independent branches
   overlap. Evaluate its true peak to obtain a constructive upper bound.
2. At an irreversible write, a selector may still face several possible
   downstream demands. The union of the mandatory positions of those
   cases is compulsory under the stated contract. Widen it to whole
   physical groups. This union gives the exact smallest safe allocation
   under the fixed observation and grouping rules.

The first union describes options. The second describes obligations.
Confusing them would treat a sufficient implementation as a necessary cost.
In a combined design, derive the mandatory base and group equalities first.
Optional wide groups can then exchange storage for fewer conversions only
where the complete service demand is nonincreasing. If more wide data
increases read service, charge that resource separately or leave this
two-resource class. A union of masks across input histories cannot be
charged as simultaneous physical storage after those histories become
distinguishable.

For the first construction one needs the mandatory base and one closure
per optional choice. Candidate capacities are the peaks of these closures
and the largest mandatory base. At each capacity take the worst required
service across graphs, allowing a different compiled program for each.
This produces a common allocation, a lower bound and a quantified gap
without enumerating all mode combinations. At zero excess at the lower
optimum the device is optimal within this class. Coarse reservations or
omitted legal schedules restrict the claim to the declared implementation
menu. Exact packet accounting alone does not close the whole-device bound.

## A proposed hardware path

A matrix result reaches its last legal choice of retained format. Serve any
available exact reader directly when the calendar allows. For the remaining
readers, the compiler supplies a grouping and a rule for choosing full words.
A hardware selector combines this rule with timely runtime observations.
It defaults to a safe allocation when a required fact is unavailable.
A shared base store receives either a quantized code or part of a wide
word. An extension store receives the remaining bits of wide groups.
The read path uses the tag and location to decode or reassemble the word.

The mechanism separates the quantization decision from the physical size
of the reserved result. A fixed full-width slot for every group would
erase the intended capacity saving. Dynamic group scales must be ready
in time, and grouping for a scale need not equal grouping for storage.
Price the data path for both. If a reader still requires full values,
a narrow copy on another branch alone cannot free the wide allocation.

[Linearly Compressed Pages](../../../literature/papers/2013-pekhimenko-lcp.md)
already combines fixed compressed slots, metadata and separate storage
for exceptions. Here wide groups split the original words across stores.
The research question is how downstream requirements and observation
timing determine the groups and capacity. The storage pattern alone
cannot establish priority.

## A design prediction at fixed arithmetic

Consider a hypothetical packet of 128 results originally 32 bits wide.
The base uses eight bits per result. Eight positions require original
words and every other position is certified for the narrow representation.
Assume arbitrary static permutations, no alternate backing copy, one packet
resident, and all eight-subsets possible except in the fixed-demand row.
The following are exact payload capacities for the proposed format.
They exclude tags, scale data, allocation structures, scratch and ports.

| Information at the write | Storage group | Maximum wide positions | Base plus extension |
|---|---:|---:|---:|
| One fixed set, packed by the compiler | 16 | 16 | 176 B |
| Variable set, hidden until later | 16 | 128 | 512 B |
| Variable set, hidden until later | 4 | 128 | 512 B |
| Variable set, visible | 16 | 128 | 512 B |
| Variable set, visible | 4 | 32 | 224 B |
| Variable set, visible | 1 | 8 | 152 B |

The calculation is 128 bytes plus three bytes per wide position. With
16-position groups an adversary can hit all eight groups. At four positions
per group it can hit only eight of 32. In this example neither earlier
information alone nor smaller groups alone reduce the guaranteed payload.
Together they release 288 bytes per packet before overhead. The one-position
row also gives a comparator for the cost of arbitrary packing. No task
tolerance, mask prevalence or hardware speedup follows from these numbers.

A compact early signal presents a further trade. In the four-position
case, if the writer has no other information and can hold exactly eight
wide groups, all eight-group subsets must be distinguishable. The count
in the note gives a 24-bit fixed-length minimum since there are 10,518,300
subsets. It assumes an observer that already knows the requirement and a
decoder that can issue the allocation in time. A 32-bit bitmap may be
cheaper to use. A smaller signal may suffice on a restricted graph family.

## When this matters for an application

The first domain question is whether the legal reader demands are known
statically, identifiable early, or still unresolved at the write. This
distinction is more informative than a histogram of values retained in
high precision. For a causal video pipeline, a later exact gather and a
simultaneous approximate branch would provide a direct test if the source
and the gather schedule exist. A dense image generator might instead have
a fixed or globally coupled tolerance. The same analysis could then prefer
static packing or rule out this path. These are candidate roles for the
domains. No claim is made that their networks realize the assumed masks.

Before any application measurement, require a justified receiver contract,
a real decision time, a structural description of the possible demands and
a baseline that can reorder, fuse, serve the exact reader early, compact
values at runtime or replay. State which design those facts select and
which observation would reverse the choice. Count all live packets, costs
of retention at the producer, conversion bandwidth and metadata. No
hardware addition is justified by a smaller payload in isolation.
