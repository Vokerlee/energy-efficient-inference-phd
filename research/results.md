# What the derivations establish

[Research map](README.md) · [Assumptions](foundations.md) · [Counterexamples](limitations.md)

These are statements from the linked derivations. Each row of the argument
has its own domain. A result about all deterministic encoders is stronger
than a result about a chosen arithmetic update. The links provide the
proofs for scrutiny. They do not certify publication priority.

## When ordinary overlap is optimal

[Proof](../notes/core/when-double-buffering-eliminates-scale-speculation.pdf) · [TeX](../notes/core/when-double-buffering-eliminates-scale-speculation.tex)

For two weight banks and independent loading, the final
previously unseen slab still needs every position to issue.
If the second and later loads each hide one panel pass and
the first two cover the early window plus one pass, alternating
ordinary sequential fills meet the lower bound. No prediction
or selective write can improve it. In the [cold example](applications.md#cold-projection)
a 3, 3, 2, 2 slab order across the first two panels eliminates
the nine-tick advantage at 140 early ticks. At 176 ticks
the bound leaves at most 33 ticks unresolved.

## One window for all output panels

[Proof](../notes/core/what-remains-after-all-output-panels.pdf) · [TeX](../notes/core/what-remains-after-all-output-panels.tex) ·
[Control](applications.md#cold-projection) ·
[One panel](#choosing-a-refill-destination)

Start with an empty array of q slabs and q possible conversions.
Each output panel needs q+1 slabs. Loads and issues serialize.
While the early window fits within a first fill, ordinary
preloading is optimal. For E extra ticks up to the number
of ready positions, indexed writes can convert each tick into
one saved late issue. A prefix loader without repeated transfers
saves at most floor(E/q) beyond that initial fill. Its first
lost channel in every early panel gives the lower bound even
under arbitrary panel order. Repetition costs at least a slab.

If (q−1) max(0,E−τ) ≤ E for a slab cost τ, the exact gap is
min(τ, E−floor(E/q)). No factor for the number of panels
appears. The local advantage can therefore be immaterial to
the full projection. A shadow context or overlap changes the
model.

## Choosing a refill destination

[Proof](../notes/core/when-a-weight-refill-needs-an-address.pdf) · [TeX](../notes/core/when-a-weight-refill-needs-an-address.tex) ·
[Conditional design](applications.md#one-active-weight-tile)

For each address compute how many positions must be ready
before the old weight rows disappear in order to meet the
deadline. Divide the smaller of early issue slots and live
packet capacity by this required count, rounding down.
That many independent scale hypotheses can rely on the same
destination. Zero required positions admits every reply.
More required positions than exist excludes the address.

For disjoint slots, local lane conversion and one context change,
the deadline is feasible exactly when these counts cover all
replies. Cycling assignments through the same list of positions
lets one issue serve several possible destinations. If a sector
cannot be replaced selectively, ordinary software may instead
rewrite a longer prefix or store multiple predictions.
An overlapping second context changes the premise.

## One early issue for four scales

[Proof](../notes/core/moving-matrix-issues-before-an-activation-scale.pdf) · [TeX](../notes/core/moving-matrix-issues-before-an-activation-scale.tex) ·
[Transfer](applications.md#mobile-scale)

When one scalar lane reads a single input, four possible
rounded digits are independent functions of that input. Count
their span for every subset of possible replies. For a packet
spanning at least two tiles this gives the exact early budget
for any four late caps. The construction permits reuse of
partial sums. A nonzero weight vector per input is sufficient
even when the panel has far fewer outputs than inputs.

An early K-wide issue saves one late issue for every scale
exactly when the last tile has at most K/4 channels. Then each
first prediction has value one under every reply. Additional
work buys savings at chosen scales. This is a new converse
for local conversions and fixed addresses, independent of
the [spatial rank argument](#one-projection-two-resource-prices).
Free nonlinear mixing across channels or a precomputed scale
changes the calculation.

## One projection, two resource prices

[Proof](../notes/core/speculating-on-the-scale-of-a-matrix-input.pdf) · [TeX](../notes/core/speculating-on-the-scale-of-a-matrix-input.tex) ·
[Independent channels](#fixed-and-adaptive-corrections) ·
[Earlier activation record](../notes/core/two-read-widths-for-one-activation.pdf)

Let groups of channels receive independent late choices.
For a group of d channels with q choices, k prepared spatial
columns leave d − floor((d+k)/q) adaptive terms, clipped at zero.
Allocate capacity by the cheapest marginal reductions.
With a full row rank weight matrix and independent difference
columns on one legal prefix, this is optimal even against arbitrary
cross-group predictions. Assign different predictions to adjacent
channels to balance the number of matches under each reply.

For symmetric dynamic INT4 the last row can force any of four
steps on the same prefix. The earlier 29 profiles per element
remain necessary at the exact matrix output even when groups
merge. Yet one common scale for 64 channels requires 48 adaptive
terms instead of 64 when no patterns are prepared. The balanced
prediction needs more metadata given an early product than
predicting the finest scale throughout. This last comparison
is exact within public fixed per-channel assignments.
These are three different prices on the same finite domain.
The witness needs at least three prefix rows per channel.
A rank reduction may disappear at the matrix instruction width.

## Simultaneous interface widths

[Proof](../notes/core/how-many-bits-must-survive-a-graph-cut.pdf) · [TeX](../notes/core/how-many-bits-must-survive-a-graph-cut.tex) ·
[Closest results](../literature/topics/11-operator-fusion-and-streaming.md)

On independent compact input boxes, assume a fixed Lipschitz
definable graph. Before seeing a query, the sender needs
d log₂(1/ε) + O(1) bits for uniform final error ε. The largest
stacked Jacobian rank over queries at a common input equals d.
The local span test is classical. Global sufficiency follows
by covering representatives of inputs with identical responses.
The proof also forces a finite stack to witness the full dimension.

These leading widths hold simultaneously on every prefix of
a stream and in both directions of a tree, when each message
can depend only on inputs on the sender side. The operation
graph itself may branch and rejoin. A bilinear read of a
matrix violates submodularity of this width by a quadratic gap.
Allowing [an earlier query](#the-price-of-sending-before-pairing)
can remove the obstruction. The constants need not be small.
This is neither a bound on codebook search time nor a price
for a discontinuous [activation code](#fixed-and-adaptive-corrections).

## Final interactions

[Proof](../notes/core/observable-interactions-across-an-accelerator-cut.pdf) · [TeX](../notes/core/observable-interactions-across-an-accelerator-cut.tex) ·
[Communication models](../literature/topics/11-operator-fusion-and-streaming.md)

A result F stays at the site owning x. The other site holds y.
Take the derivative in y of the pair consisting of F and the
gradient in x of a scalar projection of F. A rank r at one smooth
interior point forces at least r log₂(1/ε) minus a constant
bits at uniform error ε. The program can exchange arbitrary
messages. The proof uses an oscillatory integral bound on the
part of the input domain that can share a transcript.

For matrix products the rank recovers the leading total cost.
For a row of attention with independently available weights and
values it gives the exact high-accuracy coefficient in every
two-site placement. A separate binary example requires at least
31 lines in a split layout and one suffices with complete pairs
at the same BF16 receiver. Converting between input layouts can
itself cost 32 lines. Neither the finite example nor the smooth
law establishes a separation for a common producer without
checking actual access and remaining variation.

## How many packets can share a correction?

[Coverage theorem](../notes/core/sharing-a-late-correction-despite-arbitrary-early-guesses.pdf) · [TeX](../notes/core/sharing-a-late-correction-despite-arbitrary-early-guesses.tex) ·
[Saturation decision](applications.md#saturating-projection)

Group packet functions whose difference is constant over legal
continuations. If no interclass difference concentrates too much
at any value relative to the number of early guesses, the sum
of the largest class sizes gives the exact worst-case coverage
at every bias capacity. One common reference is optimal even
against multiple arbitrary predictions and late reassignment.
A single continuation certifies the whole lower curve for
each preparation. For affine responses a rank test suffices.

This result counts shared additions at specified packet outputs.
The [rank curve](#fixed-and-adaptive-corrections) instead permits
linear combinations of multiple corrections per packet.
A failure of either sufficient condition does not imply the
necessity of an indexed table.

## When to prepare a projection

[Schedule proof](../notes/core/when-a-late-bias-frees-matrix-issue-slots.pdf) · [TeX](../notes/core/when-a-late-bias-frees-matrix-issue-slots.tex) ·
[Two trained matrices](applications.md#service-through-the-second-projection)

With a common integer shift and a mutable bias before rounding,
a pending first-panel packet replaces one late matrix issue until
the second projection is waiting for its last activated input.
This gives a finite storage threshold. The proof includes bias
formation and a control charging a separate vector operation.
No input clipping is permitted. A delayed reply can consume
the entire advantage.

## Fixed and adaptive corrections

[Theorem and construction](../notes/core/how-many-corrections-must-wait-for-activation-rounding.pdf) · [TeX](../notes/core/how-many-corrections-must-wait-for-activation-rounding.tex) ·
[Classical rank completion](../literature/papers/2009-ivanyos-matrix-completion.md) ·
[Representatives](../literature/papers/1942-rado-independent-transversal.md) ·
[Bisection](../literature/papers/1987-bui-cubic-bisection.md)

An arbitrary early matrix result can be corrected by distributing
late output vectors. Some spatial distributions must be fixed
before the choice. Others can depend on it. For independent
channel menus, partition the channels. Pay the span of spatial
changes for one part, reduced by the fixed capacity down to zero.
Pay the weight row rank for the rest. The minimum sum is the
exact number of adaptive terms. A reference product is optimal
even against arbitrary early predictions.

The proof finds legal finite corners exposing every needed
rank. The compiler constructs both kinds of factors. Positive
linear prices permit a matroid intersection formulation. A
hard capacity can select an unsupported design, and the decision
is NP-complete even for three-bit fractions and binary carries.
A real-valued factor need not be a binary hardware mask. Its
generation, storage and use must still be charged. Correlated
shifts may remove the corners used by the converse.

## The price of sending before pairing

[Program and proof](../notes/core/what-a-second-exchange-saves-at-fixed-output-owners.pdf) · [TeX](../notes/core/what-a-second-exchange-saves-at-fixed-output-owners.tex) ·
[One-way principle](../literature/papers/2015-roughgarden-streaming-communication.md) ·
[Reused response](applications.md#context-message-order)

At fixed channel inputs and complete outputs by position, a message
chosen before receiving anything must work for all opposite inputs.
Stack the response derivatives at a common sender input over those
queries. Independent score and value variation plus the curvature
of normalization can make every score and centered projected
coordinate visible, even with inactive units at a single input.

After pairing, each site needs only a summary from the other half.
Two ordered messages and two simultaneous exchanges have different
costs. The proof gives three separate coefficients or intervals.
For finite inputs, a chain of legal queries extends measured
separation at large distances to distinguish even adjacent balanced
strings at send time. It does not assert numerical separation of
every adjacent pair under one fixed query.

## Anchors across a projection

[Proof](../notes/core/when-the-projection-already-pays-for-the-update.pdf) · [TeX](../notes/core/when-the-projection-already-pays-for-the-update.tex) ·
[Held-out expansion](applications.md#context-expansion)

At a receiver the remote input can act through a pointwise
projection and through arbitrary updates with a known spatial
basis. Fix one input position per independent basis column
so the corresponding rows determine the update. Each other
position independently forces the logarithm of the number of
distinguishable projected symbols. A rectangle argument adds
both directional counts. The finite proof also gives a separation
condition for approximate answers.

For a common residual and injective cross projections the one
lost position can disappear on rounding to a whole transfer.
The same input exchange then meets the optimum with or without
the global branch. No internal layout changes can reduce this
count at the specified final owners.

## Only the fused answers

[Proof and programs](../notes/core/communication-after-a-global-reduction-is-fused.pdf) · [TeX](../notes/core/communication-after-a-global-reduction-is-fused.tex) ·
[Separate outputs](#choosing-positions-jointly) · [Bit bound](#final-interactions)

At each position a local answer can depend on a projection of
the remote channels and on a common vector of pooled statistics.
The final mixed derivative splits into position blocks and a
correction of rank at most twice the summary width. When the
direct derivative has full column rank, eliminate its pivots.
Only interactions on the two hidden input kernels remain. The
readout decides which of those interactions are visible.

This yields both a lower bound against arbitrary coding and an
equality test for a constructive program. For normalization of
a linear mixture the extra rate is the rank of the cross product
of the hidden images. For exponential pooling it is zero, one
or two additional fields per position according to the residual
score and value directions, under the stated readout condition.
An anchor input resolves a cancellation that defeats a test on
identical tokens. A constant readout is a counterexample to
charging every computed moment.

Here rate means bits divided first by log inverse target error
and then by position count, in that order. No claim follows
about fixed-width execution from this limit alone.

## Choosing positions jointly

[Derivation and algorithm](../notes/core/which-positions-to-aggregate-before-transmission.pdf) · [TeX](../notes/core/which-positions-to-aggregate-before-transmission.tex) ·
[Classical intersection theorem](../literature/papers/2003-schrijver-matroid-intersection.md)

Two sites own values and scores separately. Suppose the first
also needs fixed linear measurements of the scores and the
second needs linear measurements of the values. Account for
both first. The exact leading bit cost of the weighted mean
beyond those reads is the size of a largest common independent
position set minus one. The two independence tests use the
kernels of the read matrices and the value width.

The certificate is constructive. On one side of the minimizing
partition transmit a mass and selected moments or individual
probabilities. On the other side transmit only the remaining
score differences. At equal ranks, moving a read from one half
to the other changes the residual price from half the sequence
length to two. The optimum permits arbitrary interaction.
It assumes separately recoverable linear outputs and a fixed
graph as absolute error tends to zero.

## Placing a common source

[Proof](../notes/core/placing-a-shared-source-before-spatial-pooling.pdf) · [TeX](../notes/core/placing-a-shared-source-before-spatial-pooling.tex) ·
[Trained check](applications.md#shared-source-context)

Use the original coordinates of a token on both sides. A full
local row rank makes score and centered projected-value changes
independent in a neighborhood. Two zero-sum spatial couplings
survive at the complete residual outputs. Curvature of normalization
adds directions that the derivative of an inactive coordinate
alone would miss. The two-output proof allows a different local
decoder on each site.

The same graph admits an eight-field message and a seven-field
reply when each token is complete at production. A finite protocol
quantizes projected summaries and their relative mass. The guarantee
covers an entire bounded operator input, without a claim about
image accuracy, model-prefix reachability or conversion cost.

## Directional product

[Proof](../notes/core/directional-communication-for-a-matrix-product.pdf) · [TeX](../notes/core/directional-communication-for-a-matrix-product.tex) ·
[Prior models](../literature/topics/15-accelerator-memory-and-execution.md)

The owner of a k by d contraction needs its product with n
independent unit-ball columns at another site. Let H be its sent
bits and R its return budget. For maximum column error ε below one,
H/k + R/n is at least d log₂(1/ε), and R is at least
nk log₂(1/ε). Arbitrary deterministic interaction is allowed.
A row-space description followed by unequal precision in the two
complementary spaces attains the leading terms at high accuracy.

For exact products of unrestricted signed INT4 operands of shapes
8 by 512 and 512 by 128 the sum of directional maxima exceeds 28,672
bits. A two-message plan uses 32,768. Without a description the
return requires 262,144 bits. The proof does not price the remote
computation. A fixed replicated operand or an output that collapses
different products can remove the obstruction.

## Taps after reuse

[Proof](../notes/core/when-a-narrow-tap-changes-line-service.pdf) · [TeX](../notes/core/when-a-narrow-tap-changes-line-service.tex) ·
[Port schedule](applications.md#reversible-taps)

After one full write and one full skip read, minimize twice the
record width plus the remaining tap reads times the first field.
The four-lane interface has just two nondominated pairs. Below
two reads use 21 bits out of 61. Above two use 20 out of 62.
They tie at two. A different consumer contract or retained
state between reads can change the set of feasible codes.

## Two read widths

[Proof and construction](../notes/core/two-read-widths-for-one-activation.pdf) · [TeX](../notes/core/two-read-widths-for-one-activation.tex) ·
[Common input](#identity-path-storage)

Group words by the entire tuple of answers required through the
first read. With s further bits for a lossless reader, a class of
m words needs ceil(m / 2^s) first-field labels. The sum must fit.
The same packing argument works from the last read back for
several nested fields. Even matching the two alphabet sizes
does not determine the answer.

For four BF16 words in the specified signed dyadic window the
minimum first field is 20 bits. At that width the minimum
supplement is 42 bits. Independent five-bit decoders fail even
with 44 extra bits. A group rank and offsets give a 41-byte tap
field and an 84-byte supplement for a site of 64 lanes including
one shared exponent in the first field. This is a fixed-format
software construction. Its read widths do not include physical
transaction or decoding costs. A receiver requiring only the
final output can allow different representations.

## Identity path storage

[Proof](../notes/core/what-an-identity-path-keeps-live.pdf) · [TeX](../notes/core/what-an-identity-path-keeps-live.tex) ·
[Full block test](applications.md#taesd-shared-input)

Find a product input family with K site values for which the output
at each site reveals its own word. A quantized main path may give a
constant signal on that family. If changing an unseen axial neighbor
up to distance d can change the packet, delivery must wait.
On an L by L interior, the fast bits plus log2 K times expected extra
visits are at least d(L−d+1) log2 K. For raster first visits the
information deficit recurs across disjoint d-row groups.

Both conditions are necessary for this argument. An immediate
identity needs no delayed store. A later saturation can erase earlier
variation. The lower bound charges only observable distinctions,
regardless of how the paths are fused.

## Adaptive spatial replay

[Proof](../notes/core/paying-for-adaptive-replays-of-spatial-inputs.pdf) · [TeX](../notes/core/paying-for-adaptive-replays-of-spatial-inputs.tex) ·
[One-visit predecessor](#two-ordered-interfaces)

Allow arbitrary adaptive re-reads of an immutable site with no
first-visit tag. Count repeated visits plus auxiliary transfers.
Under the same finite product alphabet, numerical tests, storage
interval and mandatory packets, the optimal worst case remains
Θ(N² / (1 + min(I, J))). I bounds first visits only. Every site
must be visited. A program with just replay or just an auxiliary
store can attain the rate.

Several continuations disclose the earlier words but the code
charges a constant times the expected actual repeated visits.
[Directed paths](../literature/papers/2026-zhang-oriented-flows.md)
with overlapping exclusions require a separate [planar cut](../literature/papers/2023-erickson-planar-cuts.md)
argument. The law gives no useful finite lower count by itself.
[TAESD](applications.md#taesd-residual-output) supplies a feasible
program whose number of repeated visits need not be optimal.

## Distance between scales

[Derivation](../notes/core/the-distance-between-activation-scales.pdf) · [TeX](../notes/core/the-distance-between-activation-scales.tex) ·
[Prediction and limits](applications.md#taesd-residual-output)

Each nonzero nearest digit can split at only one dyadic coarsening.
For a nonnegative p-bit ceiling, distance t from 1 through p
splits up to 2^(p−t) distinct fine digits. The number of allowed
distances alone misses their contribution to the required record.

After the independent TAESD check, keep its unsigned arithmetic
and constrain each site peak to one of two bins. For adjacent
steps the previously verified output tests exclude a single pass
at 68 KiB. For steps a factor of sixteen apart, a 33-byte record
fits. The two-bin deduction is conditional on enforced input
support and was made after seeing the results.

## Two dense filters

[Proof](../notes/core/two-dense-filters-with-different-memory-requirements.pdf) · [TeX](../notes/core/two-dense-filters-with-different-memory-requirements.tex) ·
[Comparison](program/derivations/producer-order-decision.md#what-a-scheduler-needs-from-the-numerical-proof)

Two constructed dense W8 filters have the same dimensions, scalar
dependencies, tap ranks, per-row and per-column histograms, arithmetic
and packet width. Their marginal outputs agree under channel symmetry.
After exact rounding one action remains injective, the other factors
through 16 group sums. At the same fast capacity and row-by-row
interfaces, the first needs quadratic auxiliary traffic and the
second needs none for large enough grids. At width 1024 a 128 KiB
ring budget excludes the first even with arbitrary orders. The
grouped ring fits using 456 of 512 lines.

With a second reader of the discarded residue, the grouped case
requires the same traffic rate as the first. These are mathematical
controls. They give no estimate of the prevalence of this structure
in trained weights.

## Two ordered interfaces

[Proof](../notes/core/when-both-ends-constrain-spatial-order.pdf) · [TeX](../notes/core/when-both-ends-constrain-spatial-order.tex) ·
[Interface decision](program/derivations/producer-order-decision.md#when-delivery-can-limit-the-saving)

Consider an N by N local operation with fixed radius, fast storage
linear in N in the proved capacity interval, one visit and final
packets. Let I and J be permitted leads over the first incomplete row
of the source and destination, respectively. With the numerical tests
in the proof, optimal worst-case auxiliary traffic is
Θ(N² / (1 + min(I, J))). A band program achieves it.

An unfinished window can force retention of many possible responses.
A completed answer held for later delivery may carry far less.
Count fresh exposures at the first sample after arrival and decode
already read sites through the actual deferred packets. Rare legal
inputs can make the latter test work even when every all-early packet
is identical. The constants need not give a useful finite estimate.
A modular sum can accept partial results without ordered packets,
invalidating the destination bound for that different interface.

## Neighboring reductions

[Derivation](../notes/supporting/two-orders-between-residual-normalizers.pdf) · [TeX](../notes/supporting/two-orders-between-residual-normalizers.tex) ·
[Decision](program/derivations/producer-order-decision.md)

For a fixed reference a normalized input can be regenerated by
address when its source is live. A skip can follow the same order.
A reduction with separately folded half-rows admits one statistic
message per half-row. A specified serial accumulator can instead
be served by rereading earlier intermediate results.

Counting these paths [reverses the ordering of two programs](applications.md#two-normalizers).
The reference arithmetic changes between the two comparisons,
never between orders within one comparison. This result gives
no optimality statement about every implementation of a reduction.
The standalone convolution lower bound does not transfer by itself.

## Source order and auxiliary traffic

[Proof](../notes/core/when-source-order-can-replace-memory-traffic.pdf) · [TeX](../notes/core/when-source-order-can-replace-memory-traffic.tex) ·
[Line comparison](applications.md#one-shot-delivery) ·
[Graph decision](program/derivations/producer-order-decision.md)

For a square of side N, let L be the maximum distance in rows the
producer may reach ahead of the first incomplete row. At a fixed
radius r, suppose each earlier site contributes g bits of
[distinguishable information](#unfinished-windows) and admits a
sufficient record of u bits. With bN fast bits, ru < b < 2rg, a
linear-size auxiliary store and bounded message width, optimal
worst-case auxiliary transfers have order N² / (1 + L).

Disjoint bands supply fresh deficits even under a data-dependent
order. A transposed raster inside horizontal bands matches the
growth rate. For W8A4 the same peak with truncation can avoid the
deficit incurred by nearest rounding. That is a causal control with
a changed arithmetic contract. The comparison of orders keeps the
arithmetic fixed. Neither comparison is an execution-time result.

## Fixed histograms in a raster

[Supporting proof](../notes/supporting/which-window-bounds-survive-a-fixed-histogram.pdf) · [TeX](../notes/supporting/which-window-bounds-survive-a-fixed-histogram.tex)

For a prescribed multiset per channel, varying only the order of
balanced early words in a fresh band loses at most C(k − 1) log2(m + 1)
bits for C channels, k symbols and m variable sites. A remote
exchange of individual lanes can still force a late step with
the same completion for both prefixes. On one constructed set of
histograms with the [existing coefficient premise](applications.md#one-shot-delivery),
at least 32,640 raster writes remain necessary.

This deduction tests whether the moments themselves explain the
obstruction. It requires the permitted permutations, a compatible
multiset and a movable late value. It does not show that the
trained upstream network produces them.

## Unfinished windows

[Proof](../notes/core/memory-across-unfinished-convolution-windows.pdf) · [TeX](../notes/core/memory-across-unfinished-convolution-windows.tex) ·
[Coefficient test and program](applications.md#window-replay)

A square stencil of radius r on a rectangle of shorter side D has
a prefix with at least 2rD − 13r² + 5r earlier sites facing holes
in one corner direction, for D ≥ 6r − 3. If K site values can vary
independently, outputs must wait and a legal continuation can
distinguish each corner change, multiply by log2 K for a one-visit
bit bound. A triangular order of corners prevents cancellation.
The prefix can depend on the input. No raw-word residency assumption
or particular convolution implementation enters this result.

For a dyadic window peak, an unseen site can set the scale and
sweep offsets across the rounding plateaus of a trained filter.
This proves separation at the delivered BF16 result. Without an
injective tap or observable readout the calculation may fail.
Fixed replays can remove at most one site's information each.
With adaptive addresses a bound from the residual list of possible
corner values requires a test on the actual continuation.

## Storage and traffic in one program

[Proof](../notes/core/compiling-activation-storage-through-a-late-choice.pdf) · [TeX](../notes/core/compiling-activation-storage-through-a-late-choice.tex) ·
[Execution](applications.md#packed-activation-stream) ·
[Placement decision](program/derivations/activation-record-placement.md)

The output of a matrix branch and a vector branch can identify
a quantized row jointly. Even a change from a leaky rectifier to
ReLU can destroy this property. Start from the required outputs,
then ask which live copies the program can actually read.

With independent packets, a common set of representatives,
different response cells there and all reads after the last write,
fix the final record to the minimum attainable with early knowledge.
Give each packet R−1 mandatory copies for R requests, and each
slot R copies. If the mandatory copies match, offer the last copy
of each packet in producer order. After D rejections exactly
ceil(D/R) cells are necessary at that prefix. One grouping and
assignment attains every such minimum. Free production order can
defer the first live cell. Unequal packet alphabets need a new test.

When each pair of labels distinguishes a common larger set and
the response cells differ everywhere, a second bound prices the link.
With k omissions per request, at least (R−1)k replies on one input
must distinguish that larger set, even under adaptive addressing.
This assumes a packet-local sender and no extra reads. The same
program attains the worst-case bound when its pair alphabets fit.
State at the source changes the available interface.

For two possible scales with m individual labels and q joint pairs
per packet, section 5 proves a sharper statement. If the two
omission sets can be disjoint and cells differ everywhere, late
addresses save k log₂(q/m) bits of retained information over blind
addresses. At those two optima the additional reply information
is exactly the same amount. This holds for packet-local replies
without assuming a common transversal for the two scales. It does
not equate the physical costs of storage and communication.

## When an address can replace advance information

[Late control](../notes/core/when-late-address-control-replaces-early-information.pdf) · [TeX](../notes/core/when-late-address-control-replaces-early-information.tex) ·
[Adaptive read test](applications.md#adaptive-read-test)

For each of R possible requests the final answer identifies a
tuple of independent packet labels. Each request uses the same
alphabet size per packet. Require the requests to have different
input equivalence classes at one common input in every packet.
To achieve the early memory minimum after a late disclosure,
each group of packets must have at least (R−1)/R as many eligible
read slots as packets. This is a local condition on every subset.

At equality in the decision-tree count, changing an unread input
within its response class cannot change the retained record.
That fixes which requests can omit the same input even under
adaptive reads. Conversely, expand and match the packet graph,
split the result into read assignments and encode one sum per
omission index. A fixed program per request suffices. Failure
excludes equality, without fixing the intermediate optimum.

## One schedule for every storage cut

[Activation schedule](../notes/core/from-output-accuracy-to-an-activation-schedule.pdf) · [TeX](../notes/core/from-output-accuracy-to-an-activation-schedule.tex) ·
[Direct check](applications.md#retention-compiler)

Prove that a label suffices for a packet and give equally many
distinguishable raw representatives at the required output. With a
common label count across packets and a separately paid raw copy,
the minimum extra cells at any boundary are the pending packet
count minus the maximum matching to later legal reads. Even
adaptive queries and arbitrary joint encoders need that state.
Assign opportunities in reverse time, with a private opportunity
at birth, to attain all those minima simultaneously.

The same calculation at an exact or tolerated output can select
different hardware. It requires the stated availability of every
read and an appropriate product of test inputs. One two-bit and
one one-bit packet suffice to defeat the simultaneous claim for
unequal widths. A late request that changes the reads needs a
separate test.

## Distortion under limited early memory

[Approximate responses](../notes/core/approximating-a-late-activation-rule.pdf) · [TeX](../notes/core/approximating-a-late-activation-rule.tex) ·
[Packed program](applications.md#response-profile-program)

Ordered integer responses admit an injective label formed by
summing over the possible probes. Count the labels near a common
answer to bound the expected error of any program with limited
early state. An explicit program groups nearby labels before
learning the probe. For a finite [delayed scale](#early-activation-conversion)
family at 65 bytes, the minimum expected squared error is between
4 and 9 for real answers and between 8 and 14 for integer answers.

Units are squared steps of the requested code, summed across
127 entries, averaged uniformly over the product family and
the later probe. The target is a delayed response. A different
task can erase these distinctions. A retained wide edge can
provide the missing information.

## Early activation conversion

[Two scales on one integer dot](../notes/core/two-activation-scales-on-one-integer-dot.pdf) · [TeX](../notes/core/two-activation-scales-on-one-integer-dot.tex) ·
[Current-input controls](applications.md#causal-activation-scales)

Positive local scales can share a single unit on a signed-byte
argument for every symmetric A4 code if their primitive integer
factors fit 18. Choose the first scale locally. Restrict the next
one to the compatible set. Integer expansion preserves the decoded
operand and uses one final scale per output when W8 shares its
scale along the reduction.

This commits the first 128 values to 65 bytes. Reproducing a
[delayed anchor](../literature/papers/2026-kang-token-anchored-activations.md)
exactly can need at least 895 bits even at a peak ratio below
three. The sixteen-candidate late control wins on matrix error.
The early construction changes the numerical map. The same
program can implement it without a new instruction.

## Scale choice across a stream boundary

[Zero activation codes and memory](../notes/core/why-zero-activation-codes-can-still-cost-memory.pdf) · [TeX](../notes/core/why-zero-activation-codes-can-still-cost-memory.tex) ·
[Finite W8 certificates](applications.md#binary-scale-test)

If both candidate codes discard the same early values, those values
cancel from the difference of squared input losses. At a matrix output
their relevance depends on cross inner products of early and late
columns. When late values can place the comparison threshold between
the responses of any two prefixes, the controller must distinguish
all prefixes. This condition includes the finite grid of the suffix.

In a BF16 family with 128 early and 128 late entries, comparing
two scales at the output of a W8 reader requires 768 earlier bits.
The same comparison at the input needs none. A larger tolerance,
a different reader or another pass can change the conclusion.
The result prices a bit of numerical control, independently of
[how an activation is delivered](#reuse-and-the-projection-deadline).

## Activation effects with quantized weights

[Four graph paths and the scale calculation](../notes/core/which-activation-effects-transfer-to-quantized-weights.pdf) · [TeX](../notes/core/which-activation-effects-transfer-to-quantized-weights.tex) ·
[Paired trajectories](applications.md#activation-transfer)

The effect of a weight change can reach later layers before
their own activation conversion. With fixed integer codes and
a live real maximum the change transmitted by one group is an
oblique projection onto its code vector. It can amplify a peak
perturbation by the square root of the group length. Non-expansion
after a matrix requires orthogonality of retained and discarded
directions in that matrix's output metric. Equal discrete scales
and equal codes instead stop this path. A skip can bypass either.

Crossing the two interventions in a complete inference run
separates changes of width from changes of output. Uniform A6
already supplies a failure of the additive prediction. This test
does not identify the internal cause of that failure.

## Reuse and the projection deadline

[When reuse substitutes for an activation codec](../notes/core/when-reuse-substitutes-for-an-activation-codec.pdf) · [TeX](../notes/core/when-reuse-substitutes-for-an-activation-codec.tex) ·
[Feeder verification](applications.md#projection-feeder)

For a repeated scan compare each prefix of line demand with
available service after crediting only avoided reads. Repetition
amplifies the per-pass deficit. Pinning the wrong lines can leave
an earlier deadline unmet. A finite ordered schedule gives both
the delivery instants and the peak live line count.

On the same [stored FP4 operands](#scale-storage-and-access)
the sequential representation saves 79 reads over nine panels.
A compiler preserving seven lines of the wider fixed representation
already meets the sequential deadline. Thus fewer transfers do
not by themselves justify a dedicated decoder. The line budget,
local state, or actual per-slot service must bind independently.

## Scale storage and access

[When four bits can include the scales](../notes/core/when-four-bits-can-include-the-scales.pdf) · [TeX](../notes/core/when-four-bits-can-include-the-scales.tex) ·
[Records and ordered regions](applications.md#e2m1-storage)

A fixed record of four scaled E2M1 blocks needs exactly 533 bits
over all finite scales, counting distinct real answers and
identifying signed zeros. Adjacent exponents reduce the minimum
to 512 bits. A base-15 tree of bounded ranks attains both. A
span of two already permits more results than a single 64-byte
line can distinguish.

A sequence has a different test. Given a fixed predictor and
prefix code, every interval of scale packets must fit within
the slots reachable under the allowed lookahead. Earliest legal
placement proves sufficiency, including at a region boundary.
An index gives another option if the reader can afford extra
line accesses. The [format comparisons](../literature/topics/08-accumulation-and-block-scaling.md#which-redundancy-can-pay-for-a-scale)
separate canonical zeros from changes to the numerical grid.

The [regeneration bound](#early-group-release) identifies where
a storage change would matter. Its BF16 accounting and the
joint FP4 code have different contracts. They cannot be combined
into a chip speedup.

## Early group release

[How early group release changes regeneration](../notes/core/how-early-group-release-changes-regeneration.pdf) · [TeX](../notes/core/how-early-group-release-changes-regeneration.tex) ·
[Two residual pairs](applications.md#residual-regeneration)

Each completed scalar of a dense convolution needs all normalization
groups of its input. Earlier products must survive in some partial
sum. Charging them to distinct targets extends the
[whole-vector placement law](#regeneration-across-residual-blocks)
to arbitrary group order, partial accumulation and scalar storage in
wide layers. A narrow readout can profit from group order. Averaging
over its release times still forces the same leading regeneration
cost for deep chains. For the two-pair example more than 83 percent
of the earlier extra work survives without external storage.

With backing memory, charge incoming reads to disjoint intervals.
A stored partial can pay at two neighboring cuts, a complete
scalar at just one. This bounds writes as well. The argument
requires full direct dots, one target per partial and accounting
for every path that can retain an intermediate value.

## Regeneration across residual blocks

[Checkpoint placement across residual normalizers](../notes/core/checkpoint-placement-across-residual-normalizers.pdf) · [TeX](../notes/core/checkpoint-placement-across-residual-normalizers.tex) ·
[Trace and placement verification](applications.md#residual-regeneration)

A short generator input can bypass an information bound on an
unrestricted operator domain. Reopening its computation costs work.
Under whole-site checkpoints and a full normalization barrier,
a skipped convolution site protects a predecessor only if its
entire consumer neighborhood is also skipped. On a square grid
a corner square loses one unit of side per layer. Convexity
bounds arbitrary mixtures by single-layer placements.

Immediately before a residual addition the earlier block output
can save work along both paths. The most recent activation can
only save its own evaluation. A half-width format for that
activation can save a boundary term in additional convolution work
while forcing an area term in extra source reads. The result
prices the dependencies of a prescribed program. It permits any
within-round order, without permitting a coded state or an early
release of partial groups.

## Replay control

[How many replay plans does a decoder need?](../notes/core/how-many-replay-plans-does-a-decoder-need.pdf) · [TeX](../notes/core/how-many-replay-plans-does-a-decoder-need.tex) ·
[Trained comparison](applications.md#trained-terminal-test)

A full-domain decoder must finish a single pass in some order.
Reserve as many future sites as the number of other taps in a
patch. This lets any pair of different prefixes be tested on a
complete patch in the proof scan, independently of visit order.
Enumerating K adaptive address programs of depth R can expose
at most KR missing sites. The storage bound survives on the rest.
For the [trained projection](#trained-terminal-contrast), a
1024-square input needs at least 19,767,144 bits even at the
specified byte observation without replay. With 2 MiB of total
state and 8192 repeated vectors it needs at least ten programs.

If [one continuation exposes a whole row](#whole-vector-replay),
permuting programs bounds the saving per repeated record by
qG(k+1)/2 bits for G rows of q-bit symbols and k = min(K,G).
Grouping rows into buckets attains the bound with sufficient
storage and divisible stripes. In the 32-group example five
late control bits allow 128-byte replay to beat direct spill on
reserved external traffic. Four do not. This stronger premise
has not been shown for the trained projection.

## Trained terminal contrast

[When the last projection needs the early channels](../notes/core/when-the-last-projection-needs-the-early-channels.pdf) · [TeX](../notes/core/when-the-last-projection-needs-the-early-channels.tex) ·
[Prediction and independent verification](applications.md#trained-terminal-test)

At the first differing site in a group, all earlier taps in its
chosen scan agree. Two continuations change just the group's
normalization. A difference of differences removes the other
groups before rounding. A finite path of background settings
bounds the rounding bins needed for the contrast to survive.
Different groups may choose different corners. Within one group
all pairs need a common scan.

This test lower-bounds the information that must cross a cut
without rereads. It applies to arbitrary early calculations.
The [replay schedule](#whole-vector-replay) requires more than
pairwise witnesses. Neither conclusion asserts that early
activation patterns arise from a trained latent input.

## Whole vector replay

[When normalization forces replay](../notes/core/when-normalization-forces-replay.pdf) · [TeX](../notes/core/when-normalization-forces-replay.tex) ·
[Finite certificate](applications.md#late-group-certificate)

A late mean can expose one of G independent groups at the last
rounded output even when every variance and every early moment
used by normalization is fixed. With P early sites and q independent
bits per group at each site, an arbitrary code without further source
access must retain GPq bits. The proof uses the actual output contract.

With an existing backing copy, one reread supplies a full site.
For m retained bits at least q(G−1)P/2, divisible stripes and
a common traffic budget, the crossover is q(G+1)²/2 charged bits
per reread. Below it a parity layout wins. Above it a separate
compressed write plus selective read wins. A permutation proof
prices nonlinear state, adaptive addresses and arbitrary combinations
of these routes. Separate deadlines require the two-budget test.

This conclusion depends on the late alternatives, independently
variable early data, full-vector read unit and paid metadata.
[Coded caching](../literature/related.md#which-records-are-read-again)
supplies the parity principle. A free preview or recomputation changes
the question. Actual parity bandwidth and timing remain separate.

## Normalization and a projected skip

[What survives a normalized residual join?](../notes/supporting/what-survives-a-normalized-residual-join.pdf) · [TeX](../notes/supporting/what-survives-a-normalized-residual-join.tex) ·
[Graph evidence](applications.md#transfer-to-a-skip-add-residual)

Two graph edges give no automatic right to budget two separate
errors. If only the add matters, vary the input by an offset per
normalization group. The normalized path is unchanged in real
arithmetic. The shortcut responds by the corresponding group sums
of its weight columns. Null directions disappear. Spatial contrasts
of the joined output eliminate all such offsets, even for an
arbitrary nonlinear main branch after normalization.

When residuals remain separated modulo that offset space, the exact
return count sums the covering numbers of the attainable projected
means at each residual. The proof gives a margin test under bounded
rounding. Known residuals, early projection and rereading the source
change which information must actually cross a link.

## Scale selection and the return slot

[Joint choice and return](../notes/core/when-a-range-test-removes-the-scale-field.pdf) · [TeX](../notes/core/when-a-range-test-removes-the-scale-field.tex) ·
[Prior numerical check](applications.md#scale-and-window-check)

A block decision changes the possible answers even with no shared
mode across lanes. First determine the actions allowed by the local
user. The remote code must cover one acceptable answer for each
input after that choice. With a restricted observation the action
must work throughout its observation class. Disjoint witnesses and
an attaining policy give matching bounds including joint encoders.

For two overlapping reductions and a sign, let a block of five
endpoints retain unit absolute error through magnitude t and
allow h = 17/16 thereafter. With real inputs up to 4h and scales
anywhere in [1,h], a 4096-bit slot for 128 lanes admits t up to 2.
Thirty more bits raise the limit to 1+h with a second range test.
Maxima alone cannot use those thirty bits to raise t. With 31
extra bits every threshold in (0,4) fits under unrestricted coding.
Independent groups of four instead need 32 extra bits beyond t = 2.
An explicit return schedule prices storage and the neighboring path.

At t = 2 a scalar map of each endpoint in isolation needs at least
88 distinct responses per position even with unrestricted levels.
Five levels attain that bound. The block maximum permits one
32-bit word per lane including the hidden mode. The comparison
requires two independent quality obligations. It does not exclude
more general vector representations or establish a trained graph
with these obligations. The counts and schedule are analytic.

## Scale metadata at fixed error

[Exact error and scale cost](../notes/core/what-a-scale-costs-at-fixed-output-error.pdf) · [TeX](../notes/core/what-a-scale-costs-at-fixed-output-error.tex) ·
[Scale test](../notes/supporting/when-scaling-attains-the-independent-set-bound.pdf) · [TeX](../notes/supporting/when-scaling-attains-the-independent-set-bound.tex) ·
[Interval certificates](applications.md#scale-and-window-check)

For an independent grid the weighted count of independent column
sets lower-bounds the exact linear response count. A ratio graph
and a unimodularity check test when allowed scales attain it.
The count has [combinatorial precedent](../literature/papers/2017-galashin-postnikov-purity.md).
Optimizing exact coincidences can miss the best approximate code.

If all input differences that can share an answer lie on one line,
count the legal steps on each parallel line and group by permitted
diameter. This gives an exact message minimum against arbitrary
encoders. In two overlapping sums an endpoint perturbation θ admits
one packet already at error θ. Simply using the nominal sums needs
3θ. A mode unknown to the receiver can reverse feasibility. Sharing
the mode across a pair of lanes restores the bound for a specified
two-mode family. A hardware grouping cannot imply scale equality.

## Activation labels and window responses

[Count, sharp extremes and construction](../notes/core/which-activation-test-changes-a-window-packet.pdf) · [TeX](../notes/core/which-activation-test-changes-a-window-packet.tex) ·
[Finite oracle](applications.md#window-label-check) · [Modular comparison](../literature/papers/2009-dickenstein-additive-edge-labelings.md)

Under a stated separation margin the numerical output determines
each integer sum. An odd cycle of pair sums can force every code
to survive even without a dominant coefficient. For neighboring
stride-one sums of any length, an additional label of one endpoint
changes the distinguishable outputs according to gaps in each
label class. Contiguous classes minimize their number. Interleaving
classes by residue maximizes it. This applies before choosing direct
or transformed evaluation.

For a concrete four-level contract, five groups of 128 lanes fit
one 4096-bit packet with a sign flag. A magnitude test of the same
width forces two. The sign construction uses five low nibbles and
two small radix-five indices per word. A literal table realization
costs 128 KiB of replicated tables across both endpoints. A program
permitted to form the same joint code is a valid competitor.

## One test for early and late service

[Exact test and counterexample](../notes/core/a-single-test-for-storage-prefetch-and-response-time.pdf) · [TeX](../notes/core/a-single-test-for-storage-prefetch-and-response-time.tex) ·
[Finite oracle](applications.md#all-dialogues-on-small-interfaces)

Each context requires a common field and one of several independent
private fields. The [attention error contract](#precision-feedback)
can induce these demands. Given a fixed deadline and packet widths
in both directions, a recurrence computes the maximum number of
outstanding bits. The total width less the early transfer must fit
both this capacity and the producer store. No nonlinear early code
or interactive protocol improves this criterion. Sending common
bits first and using a request prefix followed by an answer attains
it. Equal private widths allow a polynomial compiler.

For a row or column broadcast of k values, an orientation bit can
instead save log₂(k) − 1 bits against every request-first strategy.
This comparison assumes a power-of-two k, at least four symbols of
power-of-two cardinality and bit messages. The broadcast direction
must initially be known only at the producer.

## When to request a result

[Threshold and packet bounds](../notes/core/when-an-accelerator-should-ask-before-returning-a-result.pdf) · [TeX](../notes/core/when-an-accelerator-should-ask-before-returning-a-result.tex) ·
[Graph check](applications.md#the-actual-residual-reader) ·
[Communication baseline](../literature/papers/2022-pitassi-deterministic-rectangles.md)

A result returns to a vector unit that already knows its own context.
For coordinate maps with interval level sets, count simultaneous
changes of output. When all change tuples can be witnessed, a one-way
signature is optimal in total bits even against many-round dialogue.

For balanced joint signatures and serialized packet widths, minimize
the sum of the signature counts raised to the reverse-to-forward
width ratio over groups of requests. The logarithm in reverse packet
units, rounded up, lower-bounds every interactive protocol. A request
and response cost at most one more packet and attain the bound when
the group responses align. The reverse packet cannot be wider than
the forward packet in this result. A packet saving can leave total
time unchanged when matrix production dominates.

## Early bits for late arithmetic

[Projection proof and routes](../notes/core/when-a-quantized-branch-needs-a-side-path.pdf) · [TeX](../notes/core/when-a-quantized-branch-needs-a-side-path.tex) ·
[Two unrestricted encoders](../literature/papers/2026-zhang-asymmetric-function-compression.md)

Each late word combines an early code with an independent second
operand. If the second operand requires more than half the label
space for each early code, every pair of local label sets intersects.
A common early message must therefore leave a separately decodable
class on every lane. For balanced power-of-two partitions the exact
test is a flow from the class bits to the spare bits of reachable
banks. Arbitrary joint early codes cannot improve this test.

In the integer example a sum and a high bit require one early bit
per lane. Replacing the high bit by a low bit requires two. For
up to 64 low-bit queries even unrestricted joint late coding cannot
improve the total early width. Delaying the side write until both
operands arrive saves two bits per five low-bit lanes. This tests
a code contract, not the distribution of network outputs or device
speed.

## Reading before overwrite

[Exact converse, compiler and port law](../notes/core/which-reads-can-save-a-discarded-matrix-result.pdf) · [TeX](../notes/core/which-reads-can-save-a-discarded-matrix-result.tex) ·
[Network computation](../literature/papers/2014-appuswamy-linear-computation.md) ·
[State dimension](../literature/papers/2010-forney-shortest-basis.md)

Each independent input fills one finite-field cell. One fixed-address
write occurs at each step. The final linear result must be recoverable.
A nonterminal input direction must lie in the span of the directions
of the operations reading its word before replacement, including the
replacing step. This holds on every adaptive execution, since every
write is bijective in its own input at a fixed history. Linear updates
on that trace suffice for all inputs.

Rank r cells and at most r reads always suffice. If every r of N
columns are independent, m cells and b reads per step suffice exactly
when r(N−m) ≤ b(N−b), for r ≤ m ≤ N and 0 ≤ b ≤ r.
Cyclic placement and an integral assignment attain the bound. A
short-dependency receiver can need fewer reads. A wider cell can pack
an extra symbol and invalidate the converse. No bound on a two-write
[volume inverse](#reassociating-the-receiver) follows from this theorem.

## Reassociating the receiver

[Work bound and construction](../notes/core/when-saving-a-matrix-issue-costs-an-output-slot.pdf) · [TeX](../notes/core/when-saving-a-matrix-issue-costs-an-output-slot.tex) ·
[Activation range and scheduling](applications.md#short-volume-products)

A direct inverse from 64 independent products to eight outputs
requires at least 216 accumulator updates per tile in any fixed
invertible basis. With two lanes and programming time equal to
half the tile count per panel, more than 52 short products per
tile on average exceed the available return service. Two temporary
banks permit a partial reduction with 160 updates and a schedule
attaining the issue bound even when every product is short.
This separates reassociation from changing the order or layout.
It does not establish a minimum for general arithmetic graphs.

## When storage replaces prior knowledge

[Theorem and decision rule](../notes/core/when-one-result-slot-replaces-advance-information.pdf) · [TeX](../notes/core/when-one-result-slot-replaces-advance-information.tex) ·
[Reservation calendar](applications.md#result-slot-control)

If each event path sees successive decisions in order of increasing
signed cost, the controller can accept eligible improvements until
the first one stops helping. It then matches a planner with advance
knowledge. A fixed sequence of equal work transfers from a producer
to a consumer admits a one-scalar controller under unlimited storage.

For each fixed depth of at least two, a constructed family needs
advance information growing linearly in the number of decision pairs
to meet the informed deadline at a balanced public flag count.
A single additional result slot admits a fixed policy meeting that
same deadline. Earlier access to the next flag is also sufficient.
Check the actual reservation, release and flag times before applying
this result. A failed path-order test alone proves no separation.

## Graph sharing and exceptional returns

[Analytical proof](../notes/core/how-a-shared-input-limits-precision-exceptions.pdf) · [TeX](../notes/core/how-a-shared-input-limits-precision-exceptions.tex) ·
[Hardware decision](applications.md#binary32-return-budget)

For two linear branches on a common bounded input, the larger
absolute row sum of their sum and difference bounds the combined
magnitude. With rounding included, this can prove that no two
branches need protection together. Cover the possible requests
with the choices available before the matrix issues.

On the eight central planes of a volume filter, one fixed filter
bank makes every high digit vulnerable on some input. At most one
warning can occur per common-code tile. The exact minimax cost
with zero through three control bits is eight, four, two and one
additional issues, respectively. For any fixed bank under exact integer
reduction or full binary32 addition, retain a plane exactly when
some column has 32 times its absolute sum minus the smallest odd
magnitude above the binary32 consecutive-integer limit. All-even
columns are safe here. Independent input patches can
require all eight together. This statement concerns fixed radix-32
digits, exact raw binary32 returns and protection by channel splitting.
[The trained LTX bank](applications.md#trained-filter-control)
gives zero vulnerable columns under the declared weight encoding.
In that case a static certificate dominates the observer.

## When the compiler absorbs the burst

[Bound and construction](../notes/core/when-resident-panels-replace-a-return-queue.pdf) · [TeX](../notes/core/when-resident-panels-replace-a-return-queue.tex) ·
[Event checks](applications.md#interleaved-returns)

With two resident panels a heavy run can be interrupted. Either
the post-use hold forces another run or too little light work
remains to hide the original burst. These alternatives bound the
queue under every schedule with one load per panel and no idle
time. For 512 tiles the minimum is 72 pending vectors when two
updates can use different sources and 96 when both must use one.
The third weight context permits a single delayed vector with
independent sources. It consumes more storage than the queue it saves.

A return split into disjoint subsets needs no larger queue if
at most one child exceeds the per-issue service limit and all can
use the same resident weights. The additional products keep their
issue cost. This links [layout information](#information-for-the-accumulator)
to the alternative with a fixed basis and delayed service.

## Information for the accumulator

[Theorem and integer construction](../notes/core/what-a-window-code-must-tell-the-accumulator.pdf) · [TeX](../notes/core/what-a-window-code-must-tell-the-accumulator.tex) ·
[Cover certificate](applications.md#layout-choice)

Intersect the equivalence relations on output labels still possible
when a tile layout is chosen. At minimum update work each row may
combine only sites within one resulting block. A row split by a
label change adds at least nine updates in three dimensions, even
allowing a fresh basis of active products in each plane. A fixed
fast common-code layout needs at least 243 updates for some
two-code input, against a minimum of 216.

On the specified three-axis grid, fourteen layouts are necessary
and sufficient for all eight-site partitions at 216 updates and
at most four destinations per arrival. Four bits select a layout.
They exclude the product labels and scales. This is a service
result, without a speed claim over an interleaved spatial schedule.

## A four-destination inverse

[Proof and schedule](../notes/core/a-four-destination-inverse-for-volume-filtering.pdf) · [TeX](../notes/core/a-four-destination-inverse-for-volume-filtering.tex) ·
[Layout and service checks](applications.md#volume-return-path)

The three-axis inverse takes 216 scalar updates per output channel.
Ordinary spatial accumulation can require eight destinations for
a single product. Every fixed invertible accumulator basis needs
at least four at the peak. An integer construction reaches four
without increasing these 216 updates. Its decoder uses 17 additions
and subtractions in ten steps per tile. The same issue rate is
possible with an ordinary queue holding half a plane plus a register
under contiguous panel runs. This prices the hardware alternative.

With the stated ports, seven groups repay staged preparation
against a free direct arithmetic floor at the example geometry.
One weight slot fails to hide its overwrite hold. The claim covers
a specific integer graph and a single numerical scale per operand
group, before the next nonlinear operator.

## Exact filtering at a fixed operand width

[Proof](../notes/core/exact-filtering-at-a-fixed-operand-width.pdf) · [TeX](../notes/core/exact-filtering-at-a-fixed-operand-width.tex) ·
[Digit and geometry checks](applications.md#narrow-filtering)

For an independent integer input box, the operand span bounds the
rank-weighted demand on an affine encoder. In particular a full-range
eight-bit source leaves no room for a fixed sum of two independent
codes in one eight-bit input. For four spatial outputs with a 3 by 3
filter, attaining 16 products on the full symmetric INT8 box requires
at least 10 activation bits and 12 weight bits. Both suffice.

Require each product of any minimum-rank filter to be reconstructed
separately. Even nonlinear digit encoders need exactly 10, 44 and
184 eight-bit products on one, two and three axes respectively.
Direct requires 6, 36 and 216. Joint digit sharing and intermediate
ranks are outside this result. The savings on three axes can vanish
after charging weight programming and vector work.

## Minimal filtering under different window codes

[Response dimension and construction](../notes/core/window-dependent-quantization-and-minimal-filtering.pdf) · [TeX](../notes/core/window-dependent-quantization-and-minimal-filtering.tex) ·
[Arithmetic checks](applications.md#window-code-check)

For two outputs per axis, each input position serves a set of
overlapping windows. Fix the observed scalar maps. Sum the dimensions
of the response vectors at each position. One filter grid achieves
that count. It is optimal for arbitrary filters and linear output
reconstruction when attainable single-position changes span these
responses. Dyadic rounding gives an explicit mask including forced
zeros. With two nearby scales, adjacent equal pairs need 24 products
and diagonal pairs 28 instead of two full grids of 16.

The lower bound concerns products coupling input and filter.
Restricting input width, specializing weights or making another
observation can change the decision.

## Causal storage after a graph branch

[Six bounds and the signal law](../notes/core/causal-storage-and-the-price-of-early-information.pdf) · [TeX](../notes/core/causal-storage-and-the-price-of-early-information.tex) ·
[Independent checks](applications.md#causal-placement)

For exchangeable retirements and a fully switchable argument pool,
six integers describe all safe states per observation. They bound
the number of changes, the records held on the argument side and
their sum. Compute predecessors before intersecting across branches.
The physical construction keeps stationary records at their addresses.

For k records and a late split into k private units, each early
message can cover one demand plus the spare units and late service
in both directions. Independent changes add to that service.
Shared unit changes add nothing. Whole sectors can leave gaps even
if the extremes fit. Known-trace assignments can also fail causally
if a future reader determines which physical address must be free.

## Which activation bytes determine capacity

[Derivation](../notes/core/which-activation-bytes-determine-capacity.pdf) · [TeX](../notes/core/which-activation-bytes-determine-capacity.tex) ·
[Equal-output replay](applications.md#activation-packets)

With a global statistic between projections, every row visits each
panel once per sweep. Let H be the bytes excluding the last produced
and first consumed panels, which are distinct. If each excluded
record fits its corresponding input or sum, fixed no-copy capacity
is H plus all inputs, sums and the pinned reservation. Packing an
excluded panel can reduce the pooled peak while saving zero fixed
capacity. Packing a common record reduces both thresholds equally.
A known copy tail gives an implementable sector count from one
observed prefix length. Always charge the raw fallback.

## Five cuts for a local memory interface

[Proof and construction](../notes/core/five-cuts-for-a-local-memory-interface.pdf) · [TeX](../notes/core/five-cuts-for-a-local-memory-interface.tex)

For arbitrary lifetimes, take two directional copy calendars and
slots that can change once from argument to result after release.
Encode each transferable value by an interval track. Represent
each switchable slot by a reservation of the opposite role.
Physical addresses follow from interval assignment in reverse
order for the shrinking store and forward order for the growing one.

At fixed payload, five minimum cuts either reject the schedule or
return three bounds. They limit the maximum argument extent from
below, the dedicated argument count from above and the number of
configurable slots from below. The third term can decide feasibility
even when the first two agree. Across schedule menus, test only
admission thresholds to choose the smallest common flexible budget.

[Physical enumeration](applications.md#physical-store-assignments)
checks continuing addresses and port competition. This is a fixed
deadline test for a supplied menu. The result does not assume that
arbitrary changes of an occupied role or an unpriced reset are legal.

## Two instants and both copy directions

[Proof and algorithm](../notes/core/two-instants-determine-storage-and-copy-cost.pdf) · [TeX](../notes/core/two-instants-determine-storage-and-copy-cost.tex)

Every intermediate crossing one event can use either of two stores.
Count the private input load at one instant and private sum load at
another, plus all units surviving both. The maximum Q gives the exact
fixed capacity without moves, for any birth and last-read orders.
The nested sets reduce [Hall's condition](../literature/papers/1935-hall-representatives.md)
to pairs of instants. A sweep and two assignment passes recover the
critical pair and placement in O(n log n) for n grouped records.

If individual peaks and the private split fit, let D be the positive
excess of Q over capacity. Moving only at the event, the two minimum
volumes are the positive excesses of D over the flexible budget and
over the number of free slots, respectively. A full handover can
require an exchange register. Earlier movement can remove the reverse
term. [Independent assignments](applications.md#two-instant-check)
test both directions, including overlapping resident groups.

## Weight residency as an alternative

[Derivation](../notes/core/when-a-second-weight-context-replaces-a-bank-change.pdf) · [TeX](../notes/core/when-a-second-weight-context-replaces-a-bank-change.tex)

A resident return changes the earlier cut by releasing some input
rows sooner. In the first interval with at most one return, a split
in expansion suffices. The optimum is at one of the two integer
neighbors of the ratio of a raw plane to one input row. A return
in contraction would require another return to preserve row order.

With free selection inside disjoint resident panel groups, each side
of the dependency contributes an excess over the raw image. A fixed
split pays their sum. Changing empty units pays their maximum.
The [design comparison](applications.md#resident-return) accounts
for the second weight context and distinguishes selection from staging.

## Two cuts of an expansion

[Proof and construction](../notes/core/two-cuts-for-an-expansion-and-contraction.pdf) · [TeX](../notes/core/two-cuts-for-an-expansion-and-contraction.tex)

For an expansion into K panels, a global statistic and an ordered
contraction, at least K−2 panels survive from just before the last
expansion sweep until just after the first contraction sweep. Count
argument storage at the first cut and result storage at the second.
Each missing survivor must have moved. This bounds all panel orders
in the first interval before the next weight change can be afforded.

At zero copy volume, flexible capacity saves the positive part of the
smaller of input and partial widths minus the record width, per row.
The last expansion sweep constructs an empty suffix to reassign.
A cheaper code, free transfer service or more usable payload can
remove the effect. The [worked budget](applications.md#expansion-budget)
prices all three alternatives. This is a fixed-width scheduling rule,
even if the scale itself depends on the activation.

## Permanent slots and live copies

[Derivation](../notes/core/which-live-values-force-a-bank-change.pdf) · [TeX](../notes/core/which-live-values-force-a-bank-change.tex)

When every slot stays busy, each permanent slot follows a path through
lifetimes of the same access role. Starting a value after its birth
costs a copy. A minimum-cost flow per role attains the minimum copies
and switches together. Subtract the total number of disjoint full paths
with no late entries from capacity to obtain the minimum flexibility
without copies. With copies each role can keep its minimum count fixed.

Two traces with identical loads at every step can require one or all
slots to be switchable. One extra ordinary slot can beat both designs.
The flow is conditional on a trace. Holes can be enumerated as idle
assignments. [General no-move feasibility](../literature/papers/1991-kolen-class-scheduling.md)
already contains a hard class scheduling problem.

## Finite service after a reduction

[Finite panel schedules](../notes/core/finite-panel-schedules-after-a-reduction.pdf) derive the
minimum service time for one projected output block. A finite queue
can build a lead during a weight change. For fixed panel labels,
saturating each run and preparing in the order of consumption is exact.
With three panels and no lookahead the reachable row count grows in
discrete jumps with the allowed number of weight changes.

When changes cost time, a single sweep per panel reaches the absolute
floor precisely when all partial sums fit the result store and the
remaining raw records fit alongside them or in vector-readable space.
Place the last raw records in preparation order there. Compression
of those records cannot substitute for missing space for sums.
The [archived projection](applications.md#finite-projection) gives a
constructive fixed partition. The theorem starts after the statistic
is available and does not price the producer.

[TeX](../notes/core/finite-panel-schedules-after-a-reduction.tex)

## One global dependency

A repeated local DAG can contain matrix operations, nonlinearities,
joins and multiple readers. Price one crossing copy per value. A
linear program independent of position count gives the leading
execution time under the stated staging and resource assumptions.
A common threshold yields whole-row plans. Periodic issue realizes
their loads with fixed workspace for each fixed rational instance.

For a uniform projection, three plans suffice. Save all sums, save
inputs plus mandatory sums, or save inputs and repeat required work.
In the constructed pair, varying only the inputs to the global
statistic changes the switchable share needed for the compute floor
from 1/12 to 2/15 to 7/48. Halving the input width removes the need
only in the first case, assuming a legal code with no added stalls.

SANA queries and the first ConvNeXt V2 GRN projection illustrate
different dependencies. Their measured timings do not establish this
threshold. Test the actual working set, physical issue and legal
representations before selecting a device.
[Proof and construction](../notes/core/one-global-dependency-and-many-local-graphs.pdf) · [TeX](../notes/core/one-global-dependency-and-many-local-graphs.tex)

## Overlap and bank choice

Count mandatory early work, contributions that may move past a global
vector statistic, and final work. The fraction of completed contributions
bounds both raw inputs still needed and sums already live. Pricing writes
before the first gated operation and reads after it gives a small linear
program. For fixed representations, each phase admits an interval of
input capacities with no leading transfer stalls, possibly empty.
Intersect those intervals before installing a switchable bank region.

For the specified two-phase example a transfer takes 24 ticks per unit.
Changing 60 of 720 persistent units at one tick each gives a feasible
6,182-tick schedule against a fixed lower bound of 6,346 ticks. Both
designs have four staging units. This is a constructed service model,
with a shared issue stream, resident weights and overlapping DMA.
The result needs a fresh test if the statistic consumes the projection
itself, or if an unpriced route already provides the other role.
[Derivation and finite schedule](../notes/core/bank-choice-with-overlapping-transfers.pdf) · [TeX](../notes/core/bank-choice-with-overlapping-transfers.tex)

## Graph release

A position can wait for a vector statistic of other positions. While
waiting it needs a raw row or its open sums under the specified arithmetic.
With freely ordered one-shot production and aligned stores, minimum
backing cost equals the least weight of positions whose removal brings
the pending width within capacity. The removed positions run first
and still supply their contributions. Partial spills cannot beat this
price. Unaligned capacity admits bounds and an exact zero-traffic test.

For two phases using a global statistic the conflict between stores
persists under arbitrary tiling of rows. With small disjoint groups
or early admissible compression a fixed split can suffice. The graph
layout, deletion problem and interval integrality have established
precedents. The proof gives the two-way cost correspondence for this
interface. Weight switching and elapsed time need a separate model.
[Proof](../notes/core/graph-release-and-the-price-of-retention.pdf) · [TeX](../notes/core/graph-release-and-the-price-of-retention.tex)

## Switchable storage

A cut before the final panel charges a position for either its earlier
inputs or its live sums. Opposite requirements in two consecutive phases
give a lower bound against all legal schedules on every fixed split.
For a four-to-two projection followed by a two-to-three projection,
the proof gives matching schedules in two regimes. At equal read and
write prices, with T positions and 2T slots, switching up to T/3 slots
saves no service when an extra weight program costs at least a full
plane round trip. Free programming already benefits from the first
six-slot increment on the stated grid and saturates at T/2. Compare the
saving with the actual change cost.

The result assumes complete incoming planes, a hard phase boundary,
typed storage and blocking issue. Subtiling, free cross-role access
or overlap can invalidate the comparison.
[Proof](../notes/core/how-much-local-memory-must-change-role.pdf) · [TeX](../notes/core/how-much-local-memory-must-change-role.tex)

## Separate store prices

At equal total storage the [joint law](#operand-residency) gives 16 and 17
weight programs for two allocations with the same prefix cost. The first
completed output distinguishes them. Adding the same accumulator capacity
saves one or three programs depending on input storage. This rules out a
pooled capacity summary and independent additive prices for separate stores.
A scheduler retaining store types and order can represent both cases.
[Proof](../notes/supporting/memory-split-and-weight-programs.pdf) · [TeX](../notes/supporting/memory-split-and-weight-programs.tex)

## Gate-dependent choice

[Ratio proof and stability](../notes/supporting/when-a-gate-changes-the-precision-choice.pdf) · [TeX](../notes/supporting/when-a-gate-changes-the-precision-choice.tex) · [Frozen control](https://github.com/Vokerlee/tensor-inference-experiments/blob/ce89e554e6d36a0a2da1a09ff578939ca7d9708e/reports/statistics/2026-12-23-protected-gate/README.md)

For positive residual error profiles, reciprocal columns witness the
worst relative loss over arbitrary nonnegative gains. The comparison
is a [known multiplicative indicator](../literature/papers/2003-zitzler-epsilon-indicator.md).
The profiles and reachable gains determine which choices need to
remain possible at disclosure. A dominant output can make a single
choice sufficient throughout a region of gate magnitudes.

On four SANA calls a single coordinate gives the exact affine minimax
choice, always the same within each block. Only one call passes the
predeclared rounded-error test against both fixed controls. Reject
this selector for that objective. The bound and the observation about
gate stability still hold within their domains.

## Precision by producer order

[Proof and construction](../notes/core/precision-by-producer-order.pdf) · [TeX](../notes/core/precision-by-producer-order.tex)

For an affine receiver with independent bounded input errors, test all
coordinates to identify which groups can meet the target if protected.
Coordinatewise monotone operations admit an endpoint test. Restoring
one group can still increase the error of an individual sample.

When repeated sweeps can be permuted and the projection consumes in
its original order, putting a single larger group last need not cost
any general memory transfers. The full set must still fit. In the
saturated regime an early message must leave at least one safe group
available for the end. The minimum message count follows from the
number of group identities needed to cover all receiver cases and
the number of remaining producer slots. A recoding strategy prices
the alternative of waiting. The SANA geometry illustrates costs,
without asserting the existence of the hypothetical late gate.

## Staged operands

[Replacement theorem](../notes/supporting/when-staged-reads-match-a-direct-route.pdf) · [TeX](../notes/supporting/when-staged-reads-match-a-direct-route.tex) · [Verification](https://github.com/Vokerlee/tensor-inference-experiments/blob/c9fe3712c6a2fa6867ffbc0007250ebc4c56ff70/reports/statistics/2026-12-23-staged-operands/README.md)

When two earlier reads are available, each known result-store request
can use the slot two requests before it. With two independent argument
banks, the staged write avoids the bank needed for the simultaneous read.
Four addresses suffice. This preserves deadlines and adds a local write
and read for each copied line. Late data and a saturated single bank
can prevent the substitution.

The ownership replay checked both bank colors of 612 SANA streams and
174,762 short stream/color combinations. A separate enumerator matched
the [joint formula](#operand-residency) on 367 small budgets. The
verification covers the line interface. It gives no measured timing
advantage to a direct path or to staging.

## Operand residency

[Joint bound and SANA placement](../notes/core/choosing-which-operand-to-retain.pdf) · [TeX](../notes/core/choosing-which-operand-to-retain.tex)

For streamed inputs with one active weight context, the rows that
have released inputs and the output blocks missing rows together
force repeated programs. A further term prices the first completions
when the sum store cannot hold one full column beside the live rows.
The proof gives a schedule attaining the minimum.

For repeated full sweeps a different optimum deliberately writes some
activations to backing. Keeping the original source through all but
the last sweep avoids displacing data read repeatedly. On the archived
SANA geometry a proposed operand route uses 22,436 general memory
lines for source and intermediate data. Allowing interleaving gives
a lower bound of 25,226 lines without that route under one program
per expansion weight. The comparison leaves only a small guaranteed
margin for servicing the additional result-store accesses. It does
not establish a time or quality advantage.

## Opening shared projections

[Derivation and counterexample](../notes/core/memory-while-opening-shared-projections.pdf) · [TeX](../notes/core/memory-while-opening-shared-projections.tex)

A weighted cover prices the inputs or partial sums needed across each
cut. Consistency between covers has a [graph-theoretic precedent](../literature/papers/2017-razgon-matching-width.md).
A one-pass stream can require nearly twice the largest minimum
because old inputs and new sums must briefly coexist.

For outputs sharing all inputs, none of those inputs can be freed
until the last output starts. A linear scan over switch points
and a terminal alternative gives the exact peak. A declining
producer footprint gives a tight external byte bound at aligned
budgets. The numerical example uses identical codes in two storage
widths. It tests a capacity decision under an assumed release profile.
The graph must justify that profile and the physical device must
support pooled storage.

## Matrix panel traffic

[Proof and constructive schedules](../notes/core/weight-programming-and-accumulator-spills.pdf) · [TeX](../notes/core/weight-programming-and-accumulator-spills.tex)

One cold weight slot serves T independent output rows, each using the
same M blocks. The q local slots include the executing sum. For T a
multiple of q, each weight change can avoid q spill pairs. If every
row must visit the blocks in order, only ascending changes count.
Both lower bounds are attained for every programming budget. The note
also handles incomplete groups in fixed order.

With serialized service and T greater than q, permitting reordering
changes the preferred endpoint exactly between q(M−1)/M and q units
of spill-pair cost per weight program, apart from ties. Weights win
above this interval and local sums below it. The [archived panel](program/SERVICE.md#archived-control-and-design-implication)
is outside this interval at equal byte prices. Other producer orders,
extra programmed contexts and overlapping service require a new check.

## Projection service

[Exact schedule and compiler control](../notes/supporting/when-a-second-projection-pays.pdf) · [TeX](../notes/supporting/when-a-second-projection-pays.tex)

Two ordinary projections can produce exactly the same coarse sum and
correction as a simultaneous update. With three local slots, one shared
port, equal transfer times s and n independent updates of length c,
the minimum returned completion is the larger of 2ns and 2s + nc.
A deadline therefore bounds even a compiler that returns only a subset.

In the 40 KiB record example, retaining three K panels locally exposes
an arithmetic benefit that is hidden at one or two panels. A padded
record can remove it. Only the return stage is priced. Both competitors
must be allowed the same retention, earlier selection and omission of
irrelevant work before drawing a graph-level conclusion.

## Spatial admission

[Derivation and controls](../notes/supporting/spatial-admission-before-scale-selection.pdf) · [TeX](../notes/supporting/spatial-admission-before-scale-selection.tex)

For a row-wide two-step scale, a threshold crossing certifies the
coarse choice for all convolution windows containing it. The unresolved
rows determine how many batches need a second record. A compiler can
also price each record from the column sums of absolute weights.

The [SDXL schedule](https://github.com/Vokerlee/tensor-inference-experiments/blob/e2837e39a86b239eade8d4021a7a1c86c316a339/reports/statistics/2026-12-20-sdxl-groupnorm-prefix-window/README.md)
supplies a concrete producer cut with 1152 KiB for parked results.
At an illustrative weight bound of 32,768 and sixteen batches,
ordinary sums fit through nine undecided batches and the proposed
layout through twelve. Three constructed arrangements with the same
histogram cross both boundaries. This predicts storage admission only.
The archived model used BF16 and supplies no measured integer occupancy.

## Late activation scale

[Algorithm and proofs](../notes/core/shared-preprocessing-and-late-scales.pdf) · [TeX](../notes/core/shared-preprocessing-and-late-scales.tex)

A vector reduction selects one of two adjacent dyadic steps. The matrix
unit can project whole panels under alternating choices, retain ternary
differences and correct the mismatches exactly. For one row of 256-entry
panels with a single 32-bit weight-dependent word per output, saving one
worst-case late read costs two early slots and one additional total read.
The proof permits adaptive addresses and arbitrary encoding.

A second path accumulates signed weight corrections while the weights
are present. For 1,280 pending coordinates, retaining the coarse sum
and correction takes 44 bits per output against 51 for two ordinary
range-sized sums. The exact minimum is 42 at disclosure for one
independently encoded output with free activation information. These
are analytic limits. Concurrent updates and real scheduling remain
the application test.

## Arithmetic recovery

[Proof and constructions](../notes/core/reconstruction-with-full-operand-access.pdf) · [TeX](../notes/core/reconstruction-with-full-operand-access.tex)

Allow all operand reads and free affine work, with exact real outputs and
two independently varying operands. At a smooth point, a projection
removes the direct second derivatives of the stored scalars. The rank
of the remaining mixed coefficients bounds the number of charged
products and smooth unary operations, even for nonlinear preprocessing.

For a shared variable filter, keep s scalars and require all output
positions again. Select the remaining positions to minimize the union
of their input windows. Its size times the number of input channels
is the exact cost. Interpolation attains it for irregular sets too.
For a 2 by 2 output tile and a 3 by 3 filter, the optimum per channel
is 16, 15, 12, 9 or 0 as the retained count runs from zero to four.
With disjoint input footprints, concentrating records on complete
tiles can outperform spreading them equally.

If a later request selects one independent matrix row, partial products
from different rows can instead share a scalar. The storage requirement
is the sum of the product deficits divided by the common row length,
rounded up. A linear table of completed answers can require more slots.

These are recovery costs. Fixed trained weights, limited precision,
linear transforms, preparation and port timing need separate treatment.
The [read bound](#limited-reconstruction) and the [conditioning audit](#shared-conditioning)
address different restrictions. For the arithmetic baselines see
[Winograd](../literature/papers/1980-winograd-arithmetic-complexity.md) and
[Lavin and Gray](../literature/papers/2016-lavin-fast-convolution.md).

## Limited reconstruction

[Proof and construction](../notes/core/storage-under-limited-reconstruction.pdf) · [TeX](../notes/core/storage-under-limited-reconstruction.tex)

Suppose a late input selects r of n independent activation signs. A
nondecreasing convex scalar operation follows their scaled sum. Let t
be the most signs that can be omitted while the resulting output
interval still fits twice the tolerance. Put k = r − t. A family of
supports with pairwise intersections below k yields a forced identity
matrix after thresholding the answers. Its rank bounds every retained
representation with limited adaptive reads, using the
[decision-tree method](../literature/papers/2001-radhakrishnan-membership.md).

With every support possible, allow $a$ raw sign reads and $b$ retained
word reads. Additional storage has order $n^{(k-a)/b}$ when $a<k$,
$b$ is a positive divisor of $k-a$ and the fixed word holds the partial sum.
Storing sums attains the order. For one retained read and no raw reads,
limiting the choice to any one of several disjoint regions of width w
gives order $nw^{k-1}$ for $k>0$ and words large enough for a k-term sum.
The support family must still be unknown when the record is built.

These are restricted analytical results. The [conditioning audit](#shared-conditioning)
motivates the recovery question but does not supply these independent
signs. Real widths, usable ports and numerical distinctions must be
established at the cut. Unrestricted arithmetic with full source access
can regenerate the result without extra state.

## Shared conditioning

[Source bound and graph audit](../notes/supporting/shared-source-of-attention-refinements.pdf) · [TeX](../notes/supporting/shared-source-of-attention-refinements.tex)

With fixed weights and deterministic text conditioning, all refinements
derived solely from the caption have at most as many joint states as
their source. In the archived LTX-Video text pipeline one 128-position
branch needs at most 2,048 bits for identifiers and masks. Even a single
4,096-channel value row cannot vary freely in all bits of a binary plane.
This excludes the independent-row premise of the [prefetch bound](#feedback-and-prefetch)
on this input family. It does not exclude useful precision feedback.

LTX and SANA project one caption into many per-block keys and values.
If weights and replay time permit, a reader can regenerate them from
that caption. With unchanged prompts, LTX can also reuse the projections
across calls. In the archived guided LTX shapes the BF16 caption occupies
2 MiB versus 96 MiB for all value tables. Dense value projections span
about 18% to 0.10% of denoiser MACs across the video geometries. These
are analytic costs. No arithmetic saving establishes exposed latency,
and an error limit on the final image need not force individual bits.

## Feedback and prefetch

[Allocation theorem and construction](../notes/core/precision-feedback-under-compiler-placement.pdf) · [TeX](../notes/core/precision-feedback-under-compiler-placement.tex)

Start from a physical separation with independent refinement packets on
one side and a reader input and final output on the other. The output
must determine the demanded packets given the reader input. A kernel
test gives sufficient conditions for realizing these combinations from
one linear producer. Conversely a locally recoverable query can remove
the need for a request if its computation fits.

For every forward symbol grant all reader inputs that could already
influence it. Conditional information in the resulting common histories
turns any legal coded schedule into a fractional allocation of packet
bits. A weighted inequality certifies infeasibility even after fusion,
recomputation or moving a matrix product. An integral allocation is
constructive on one ideal interface when both sides know the history.

If any k of n equal packets can be required and p bits fit before
disclosure, prefetching p/n bits from every packet is optimal when
aligned. With a full-rate transfer time T and disclosure at t within
it, the ideal remaining transfer takes (k/n)(T − t). Independent work
can hide the saving. This extends the [serial rule](#precision-feedback)
to a separate return path. Fixed initial views, all routes, adequate
retention and the actual final quality contract must be checked before
applying it to hardware.

## Precision feedback

[Theorem and construction](../notes/core/feedback-and-activation-precision.pdf) · [TeX](../notes/core/feedback-and-activation-precision.tex)

For a fixed graph, suppose any acceptable final output identifies the
same packets that suffice to evaluate it, given the reader input. A
static sender must cover their union across inputs when the packets
vary freely. A receiver can instead request a set containing the actual
demand. On one serial link the optimal cover weights each set by the
reverse alphabet size raised to its forward cost in slots. The rounded
logarithm of the minimum total weight gives the worst service time for
wide packets. Even interleaved coded exchanges obey this bound. The proof
extracts a single sender input on which every demand is covered.

This extends the [fixed descriptor](program/ARCHITECTURE.md#minimum-early-descriptor-for-a-family-of-width-assignments)
to variable requests, charged replies and arbitrary interaction. A
common support condition quantifies the required packet width. The
[numerical example](../notes/core/feedback-and-activation-precision.pdf)
uses dense softmax rows and one refinement bit per value. The worst
demand changes with simultaneous query coverage even when individual
rows are equally concentrated.

The service saving transfers to final time only under a mandatory serial
phase or additional scheduling bounds. A producer with the scores, a
later operator that removes the required distinction or a placement
that avoids the link can invalidate the comparison. No measured model
or device gain follows from the construction.

## Final completion

[Proof and examples](../notes/core/end-to-end-value-of-early-results.pdf) · [TeX](../notes/core/end-to-end-value-of-early-results.tex)

Fix the final output contract. Suppose each plan finishes at the latest
of its release times plus the corresponding downstream path lengths.
Allow both compilers to choose a plan per graph. When the path lengths
obey exactly a system of difference bounds, each proposed plan has one
test workload that aligns its effective paths. If no single old plan
matches it there, the new device wins on that workload. Otherwise the
matching old plan covers it on every workload. This extends the
[fixed-order comparison](program/SERVICE.md#replacing-a-timed-region-under-bounded-release-skew).

The maximum error from relaxing the graph family is bounded by the
largest distance to a realizable workload, measured by the spread of
path-length errors. The bound is sharp across unrestricted menus.
For one ordered packet port, free slots after each prerequisite and
the mandatory restoration work give exact effective releases.

In the [SANA ledger](#recomputable-data) a downstream reader seeing only
the first row and final producer time, with unchanged opportunities to
shift later, limits the saving to 4,608 model ticks. A reader gated by
producer completion alone saves zero. Actual projection timing requires
its dependencies and shared resource calendar. A change in that calendar
can change the answer even with identical first and last times.

## Recomputable data

[Schedule comparison and proof](../notes/supporting/service-value-of-recomputable-data.pdf) · [TeX](../notes/supporting/service-value-of-recomputable-data.tex)

The SANA-Sprint residual has a resident channel multiplier. Static
last-read reuse is legal in the archived join. Source overlap also
survives the stripe boundary, so retaining the expanded halo cannot
be justified by loss of the input. If some source sites really are
missing, an ordered separation test gives a conditional information
bound for the residual after the nonlinear stencil.

For a first-output deadline $D$, compare the previous best completion
with the best completion on the changed device restricted to previously
feasible plans. Compare that again with the unrestricted new optimum.
The second difference measures the gain from newly feasible schedules.
If the first output advances by at most $h$ ticks, this gain requires
a plan whose old first time lies in $(D,D+h]$.

With two result banks, adding a second argument bank can save 32,740
or 31,851 model ticks in two windows each 1,536 ticks wide. Over the
old feasible menu the saving is at most 4,608. At a first-row deadline
of 2,123,072 or later the modeled full-plane control wins on both
devices. The next consumer supplies no required deadline in this ledger.
These schedule comparisons do not predict device time.

## Shared matrix producer

[Observation threshold, optimal error and finite construction](../notes/core/shared-producer-and-branch-information.pdf) · [TeX](../notes/core/shared-producer-and-branch-information.tex)

An encoder sees $Wz$ on a Euclidean unit ball. A sign from $a^\top z$
selects a function of $Wz$, with $\|a\|_2=1$ and exact ties excluded.
If $a$ lies in the span of the visible rows, a local linear combination
recovers the score. Otherwise the least worst-case message count cannot
improve until extra linear observations can complete that span. Even an
adaptive policy with a smaller budget sees an identical transcript on
opposite sides of an interior tie at every ambiguous activation.
This statement concerns arbitrary encoding and one fixed-length link.

For final rows $c_i^\top z+\sigma d_i^\top z$ with both terms locally
available before applying the sign, the exact error floor without it
is $\max_i D_i$ when the sign is unresolved, with
$D_i=\|(I-aa^\top)d_i\|_2$. Taking the magnitude of the signed operand,
subtracting $D_i$, clipping below at zero and using the fixed sign of
$a^\top d_i$ attains this bound. The [finite code calculation](#finite-activation-codes)
applies to the rows projected onto the tie plane. The proof also gives
a finite grid where incomplete coordinate reads fail under a stated
budget. A source sign and a local reduction are priced separately.

The scalar rule assumes its operands are available. Reading extra rows,
forming dense combinations and broadcasting a result require service.
Quantized observations, a discrete input set, margins or feedback can
change the indistinguishability argument.

## Finite activation codes

[Joint precision bound and construction](../notes/core/finite-activation-codes-at-branch-boundaries.pdf) · [TeX](../notes/core/finite-activation-codes-at-branch-boundaries.tex)

An encoder sees a payload on a Euclidean ball. Every route is possible
for every payload. The decoder sees a finite message and a group of
possible routes. For linear final maps and a common absolute tolerance
per coordinate, let $D$ be the smallest error with the full payload but
without the missing route information. On a unit ball this is half
the largest distance between corresponding rows inside a group.

For $D>0$, find each direction where a pair reaches this distance.
Project the corresponding row midpoints onto the tangent plane and
take the maximum rank $r$ across directions, stacking all pairs active
at the same direction. If $r>0$, the minimum fixed-length record at
error $D(1+\delta)$ costs $(r/2)\log_2(1/\delta)+O(1)$ bits as
$\delta$ decreases to zero. A volume argument covers arbitrary encoders.
Quantizing radial depth and the relevant tangent coordinates attains
that order. The proof treats zero rank and zero floor separately.

Broadcasting one signed component and applying a common sign to
separate components give equal individual row tests, yet the leading
bit coefficients are $n/2$ and $1/2$ for $n$ outputs. A finite input
grid also separates paid route delivery from every payload-only code
at an explicit budget. A branch returning an absolute value can omit
the signal on the same score interval. The asymptotic law assumes fixed
matrices. Applying the finite test requires reachable joint inputs and
a charged selector. Neither result assigns a workload tolerance.

## Score observations

[Placement proof](../notes/core/score-observations-and-placement.pdf) · [TeX](../notes/core/score-observations-and-placement.tex) · [Single-user caching comparison](../literature/papers/2016-wang-sequential-coding.md)

For a fixed set of independent candidate blocks, the receiver term below
also follows from the static caching region. Finite sender storage adds
a joint capacity test. The next question is which candidate sets can be
produced by the graph.

For $q$ scores varying near a tie independently of the payload, some
path of an adaptive tree of scalar observations leaves at least $q-h$
possible winners, where $h$ is the rank of the affine observations on
that path. Finite-valued quantizers are allowed. A perturbation invisible
to all those rows would otherwise produce a new winner on the same path.

Write $k(t)=\max(t(m-\ell),tm-r)$ for the placement cost below.
If an observation costs at least $c$ early slots and a pair comparison
costs exactly $c$, the least early budget is
$1+\min_{1\le t\le q,\ k(t)\le d}(c(q-t)+k(t))$ for receiver capacity
$d$. A comparison eliminates one candidate. Perform it when needed to
fit storage or when the transfer saving exceeds its cost. Under the
eight-route contract the minimum rises from seven to fifteen slots.
The bound assumes exact block recovery, a reserved late selector
and shared early service. A score margin, prior reductions, correlated
outputs or a tolerance on a later tensor require a different test.

## Routing and retention

[Joint capacity proof](../notes/core/routing-and-retained-activations.pdf) · [TeX](../notes/core/routing-and-retained-activations.tex)

At a known handoff, the same receiver record must support the early
interface, the sender's remaining state and every possible late message.
For exact linear records, intersect its row space with each required
output space. If the requirements share a coordinate basis, selecting
coordinates suffices even against dense linear codes.

For $t$ independent candidate blocks of $m$ symbols each, an independent
early scalar and one late request, the minimum useful receiver record is
$\max(t(m-\ell),tm-r)$, given sender storage $r$ and late transfer
$0\le\ell<m$. It must fit both receiver storage and the early transfer
after reserving the scalar. This also covers arbitrary deterministic
coding of full finite products with exact answers. The proof constructs
a placement and optimizes how many binary route questions to ask when
they compete with early transfers. Eight routes can force exactly two
questions even with variable-depth policies.

For linear records on the unit ball with the early answer exact, the
same block test holds below worst-case Euclidean error $1/\sqrt{t}$
at a leaf. Equality can permit a smaller dense record. These are service
and approximation conditions. A graph must supply the route questions,
independent inputs and residual budgets before this predicts a schedule.

## Collective error

[Partial reads and future responses](../notes/core/collective-error-and-unread-inputs.pdf) · [TeX](../notes/core/collective-error-and-unread-inputs.tex)

An early scalar answer with absolute tolerance $\epsilon$ leaves at
most $2\epsilon$ of variation over its possible completions. A second
receiver determines how many earlier inputs remain distinguishable.
For a finite family $X$, let $K$ be the maximum size of a subset whose
remaining answers differ by at most $2\epsilon$ under every common
future. With at most $u$ unread variable coordinates of $b$ bits each,
one-pass state satisfies $M+bu\ge\log_2(|X|/K)$. Simulating all futures
from the same state accounts for adaptive unread positions without
transmitting their addresses separately.

In a two-average construction, no individual activation or gate changes
an answer by the tolerance. Independent future signs can still reinforce
a whole row of discrepancies. At a shared deadline every fixed gate
list requires more than 50 MiB, while a pair rule fits 48.125 MiB.
A common sign allows cancellation. Keeping independent signs and
sending row sums instead of the mixed output gives a fixed schedule
below 17 MiB including the consumer. These are service-model bounds at
a chosen worst-case tolerance. The interface change relocates work.

## One output deadline

[Forced reads and a causal schedule](../notes/core/deadline-and-precision-order.pdf) · [TeX](../notes/core/deadline-and-precision-order.tex)

At a time when the remaining output capacity cannot carry both results,
some final entries must have left. If one branch still has an unresolved
gate that can change every entry, they belong to the other branch.
Intersect the inputs required by every legal choice of those entries.
Values already consumed there must remain distinguishable whenever the
unresolved branch can later expose their differences. This derives a
storage test without prescribing an intermediate allocation.

In a one-pass family with $2q$ activation tiles, half wide, and
$D=q^2$ codes per tile, a fixed gate-sample list needs at least
$\lceil(q-\ell)\log_2(2^{8D}-2^{4D})\rceil$ bits by a deadline of
$3q+\ell$ service epochs. The online rule settles one tile per pair,
preferentially the wide one, without a future mask. With $q=128$ and
1762 KiB it finishes in 384 epochs. The bound rules out every fixed
list through 401 epochs. It gives no matching schedule at 402.

Only final outputs can be transmitted, with no reread or spill. The
rule pays for recomputation. With the same dimensions and deadline,
replacing global mixing by row independence gives a fixed schedule
using at most 754 KiB. The numbers are analytical service and state
bounds. They are not measurements of a device or trained network.

## Precision and issue order

[Order choices and the memory bound](../notes/core/precision-and-issue-order.pdf) · [TeX](../notes/core/precision-and-issue-order.tex)

For each activation pattern $S$ of expensive groups, a controller can
request one of the early gate sets $J$ in a menu. The largest unavoidable
remainder $r=\max_S\min_J |S\setminus J|$ adds at least
$r\log_2(H/L)$ bits over an all-small unread payload. Here $H$ and $L$
count receiver-distinguishable block values in the two formats. The
proof allows joint compression. It uses two legal continuations toggling
one unread gate and charges every address-dependent state.

With four large tiles among eight and four early requests, the best
remainders for one, two and unrestricted choices are 4, 2 and 0.
At one deadline a format mask attains 24,832 bits of peak storage,
while any single early set requires at least 28,416 bits. The argument
extends to an interleaved scalar reduction with a hard early read budget.
The established distinction is between fixed and input-dependent logical
orders. Conditional compiler code can implement the latter. Early pooled
gates or a delayed allocation can remove the obstruction. The numbers
are a construction, with no claim about trained-network prevalence.

## Reading before release

[Packet order, uncertainty and capacity](../notes/core/reading-before-release.pdf) · [TeX](../notes/core/reading-before-release.tex)

One stream supplies both channel reductions and a matrix product.
If a common prefix can hide every allowed remaining response, the best
fixed order matches the best adaptive order for worst-case reserved
space. This requires mandatory reads, no preview and common service
costs. The gate domain matters even at identical channel support.
With orthonormal one-output responses, squared tolerance $\tau<1$
and $q$ unknown channels, a unit sum of absolute gains needs
$\lceil q(1-\tau)\rceil$ directions. A signed unit Euclidean ball needs
all $q$.

Suppose every matrix row visits the same $g$ channel groups in order.
With $D$ unread packets spanning $h<g$ groups, at least
$\lceil D/h\rceil$ matrix rows are live. A fixed interleaving attains
the bound. Compare this storage plus the remaining correction records
with leaving a whole row untouched. New work using the released memory
can make an intermediate order optimal. Without that overlap the
original reservation can dominate and remove the advantage.

For a shared normalization denominator, completed numerators can
contribute to a separate coefficient tensor. Its extra product, output
storage and transition must be priced separately. The packet theorem
alone does not establish a saving for global normalization.

## Correction budget

[Late gains and affordable corrections](../notes/core/rank-and-row-crossover.pdf) · [TeX](../notes/core/rank-and-row-crossover.tex)

Fix the prefix residual and select one spatial correction space before
the vector gain arrives. Its exact required dimension is the rank of the
concatenated possible output errors. For gains spanning channel space,
it equals the residual rank on channels with nonzero weight rows, even
for one output. For positive tolerances, a weighted concatenation gives
a necessary spectral test. For a symmetric family with one
exceptional channel among $m$ (a power of two), $b$ early message bits
and $r$ retained spatial directions, the exact condition at fractional
contrast budget $\eta$ is $2^b r \ge m(1-\eta)$. A balanced group index
and orthogonal contrasts attain it. The common mean carries no information.
This complements the [linear record test](program/COMPOSITION.md#which-early-projections-survive-a-late-vector-gate)
by fixing the prefix and varying its legal future after basis selection.

A separate bound clips the leading singular values before crediting
the largest row exceptions. This prevents counting the same correctable
energy twice. On [18 archived blocks](https://github.com/Vokerlee/tensor-inference-experiments/tree/e2837e39a86b239eade8d4021a7a1c86c316a339/reports/statistics/2026-12-22-grn-precision-crossover)
the disclosed-gain bound already excludes 16 input and 13 output
placements for the specified INT4 record at matched INT8 projection
error. The data do not establish which future gains a prefix permits.
See [application limits](applications.md#matrix-decisions).

## Placing a correction

[Reader and placement proof](../notes/core/safe-correction-before-matrix-readers.pdf) · [TeX](../notes/core/safe-correction-before-matrix-readers.tex)

For a fixed linear reader $D$, removing an orthogonal projection $P$ of
the residual never increases its output norm exactly when
$(I-P)D^TDP=0$. Starting from desired modes, close their span under
each required $D^TD$ to construct the smallest safe extension. Combine
paths to a common output before testing. Changes of nonlinear regime
require separate analysis.

Before arbitrary pointwise channel mixing, a constant correction across
positions is universally safe exactly when it is a common multiple of
the residual mean, with factor between zero and two. Independent rounding
can spoil this property. An exactly represented common binary shift
of the live sums removes at least eight ninths of the **mean component**
of squared output error. That component can vanish. If the spatial
projector has lower rank than the residual, some matrix reader receives
nonzero error and no improvement.

A padded convolution can make the same raw correction harmful. Under
independent center and unit-shift taps and at least two channels, universal
safety forces a fixed linear raw residual map to be a scalar contraction.
Correcting the logical window matrix restores the guarantee. The required
linear summaries per channel for an exact all-tap mean change from one
for circular shifts to nine for zero-padded $3\times3$ windows on a
rectangle of side lengths at least three. Implicit im2col and Winograd
can target the same corrected output in exact arithmetic. Their execution
costs and intermediate rounding differ.

## Observations and corrections

[Response and interaction proof](../notes/core/observations-and-correction-modes.pdf) · [TeX](../notes/core/observations-and-correction-modes.tex)

Fix the codes, target output and squared error. Cross two decisions,
revealing an extra statistic and allowing extra correction modes.
For a linear response, even an all-knowing controller cannot correct
the target component perpendicular to its output directions. If that
error exceeds the budget, stop refining the statistic for this action.

With arbitrary real coefficients per observation cell, a common
least-squares fit of the new response columns by the old ones in every
subcell is necessary and sufficient for the value of more information
to never decrease for any target. The test allows a different fit per
coarse cell. A failed test only establishes the possibility of overlap.
A later vector gate can make the two improvements interchangeable.

For channel gains shared over spatial positions, a contracting projection
can still preserve every gain direction. The test uses the entrywise
product of the spatial and weight Gram matrices. The archived ConvNeXt V2
comparisons show surviving effects and cancellation. They neither
establish this rank nor measure the four matched optima. Changing the
output, the legal policy class or a nonlinear regime changes the test.

## Precision before a gate

[Placement proof](../notes/core/precision-placement-for-gated-tensors.pdf) · [TeX](../notes/core/precision-placement-for-gated-tensors.tex)

Suppose a group of activations feeds both a mean-dependent multiplier
and the values that multiplier scales. A large output can force the common
reconstruction scale high enough that every small activation must use code
zero. Those small activations can still change the large output collectively.
This forces extra information across the write using only a tolerance on
the final products. A sufficiently flat gate permits ordinary rounding.

For $k$ groups of length $n+1$ interleaved in batches of $p$ after a common
first position, the stated gain and error conditions give $\Theta(k)$
side bits and $\Theta(k+p\log n)$ working bits for $n\ge3p$. The proof
reduces the final product test to
[parallel counting](../literature/papers/2024-wang-approximate-counting.md).
It fixes a bounded integer code and one multiplier per group. It allows
arbitrary computation on the complete record. Reachability of the input
family and the timing of the first writes are essential.

The implementation accumulates the gate input before discarding precision.
An error allowance for the unseen suffix can let it release the counter
before the last code slots are due. Those slots can then serve as scratch.
This recovers capacity at the cost of updates to the result array. A
dedicated accumulator, a grouped schedule and a wider stored tensor
are alternatives. No hardware throughput advantage is implied.

## State for shared reductions

[Streaming quantizer proof](../notes/core/state-for-shared-reductions.pdf) · [TeX](../notes/core/state-for-shared-reductions.tex)

One causal write emits an integer code per activation. A group of readers
checks sums of these codes. In each phase count readers with a fresh
position exclusive to each within the group. Histories that leave the same
state can accumulate different errors. The fractional parts of the inputs
force a minimum growth of that uncertainty across phases. This gives a
lower bound even when the rounding rule changes at every position.

For a tensor with side $n$ and $d$ axes, require all axis-line sums within
$B$ output steps. With fixed $d \ge 2$ and a fixed positive number of
discarded bits the optimal state scales as $\Theta((n/B)^{d-1})$ for
$2^{d-2} \le B \le n/(16d)$. The lower bound allows every fixed permutation
and independent fractional input choices. Tiled mixed differences attain
the order with adequate code range. For a fixed tolerance on means,
the admissible sum error grows with line length and a bounded tile suffices.

A single known axis permits a scalar residual if production can follow
its lines. With a fixed row scan, even a known column query can require
line storage. [Coordinate Attention](../literature/papers/2021-hou-coordinate-attention.md)
uses both means and a direct path. Computing the means before quantization
bypasses the shared-code requirement. The direct path also needs its own
quality check. Neither the network tolerance nor a cycle saving follows
from the state bound.

## Cost of a shared device

[Program construction](../notes/core/substitutions-from-graph-dependencies.pdf) · [TeX](../notes/core/substitutions-from-graph-dependencies.tex)
and [precision at publication](../notes/core/precision-at-publication.pdf) · [TeX](../notes/core/precision-at-publication.tex)

When legal program choices close under prerequisites and two demands move
in opposite directions, testing one closure per choice yields a lower cost
bound and a feasible common device. The gap is bounded by the extra peak
needed to combine individually affordable choices. For a wide-or-narrow
write with mandatory positions, the exact safe set is the union over cases
still indistinguishable at issue, extended to complete groups. Earlier
information and finer groups can each be useless alone yet useful together.
See the [design comparison](program/derivations/graph-to-precision-design.md)
for the scope of both results.

## Restoring precision

[Output tests and causal decisions](../notes/core/precision-fallback-on-graphs.pdf) · [TeX](../notes/core/precision-fallback-on-graphs.tex)

A wide value beside a narrow one can violate a tolerance that both narrow
values meet. If each final test depends on at most two binary decisions,
the rejected combinations give implications, required choices and
alternatives. Identifying decisions with identical visible histories yields
one causal constraint graph. With implications alone, reachability from the
required vertices gives the least wide policy. Alternatives may leave no
least policy. The [design consequences](program/derivations/graph-to-precision-design.md#which-decision-should-the-signal-control)
compare three implementations under the same output test.

[Family cost note](../notes/core/price-of-generality.pdf) · [Proof and counterexample](../notes/core/price-of-generality.tex)

For two independently priced integer resources, suppose every pair of graphs
admits a common device at budget B. If h is the longest internal gap in the
witnessed splits for any graph, the construction gives one device for all
graphs at cost at most B+h. When all feasible splits are intervals at the
largest pair optimum, this optimum is exact for the family. A missing
witness gives no lower bound. This result concerns one cost objective.
The next result preserves requirements over a range of capacities.

## Representative graphs

[Two-resource bound](../notes/supporting/graphs-preserving-resource-requirements.pdf) · [Proof and example](../notes/supporting/graphs-preserving-resource-requirements.tex)

Fix accuracy, deadlines and inputs. Each graph runs alone and is known
before compilation. At each of $m$ ordered memory capacities, take the
minimum transfer budget for each graph over its feasible plans, then the
maximum over the family. Assume every minimum is an integer from $0$ to
$R$ and extra capacity can be left unused. For an integer allowance
$d\ge 0$, at most $\min(m,\lfloor R/(d+1)\rfloor)$ graphs suffice to
preserve this maximum within $d$ transfers at **every** capacity.
The bound is sharp even with at most two choices per graph.

The proof selects a worst graph at the largest capacity still violating
the allowance. Its cost also bounds all smaller capacities from below.
Each subsequent selection raises that bound by at least $d+1$.
This limits the number of witnesses retained once the costs are known.
Deriving those costs without exhaustive search remains open.

## Choosing a memory bound

Start with the **legal continuations** of a prefix. A common future
that forces opposite answers separates two states. A controller also
has to update its state as each new symbol arrives. The [graph argument](#graph)
explains why solving the final decision at isolated cuts can miss this cost.

The table gives optimal peak bits up to additive constants for deterministic
one-pass controllers with public time and unrestricted transition work.
Logs are base two. Symbols come from fixed finite alphabets. All combinations
across steps are legal. A shared activation contributes one joint symbol.
$N$ counts symbols per group unless separate lengths $N_j$ are given.
Open the linked result for its precise hypotheses.

| Input order and decision | Quantity to determine | Peak bits |
|---|---|---|
| [One joint stream](#decision-directions) | Rank $r$ of directions visible to the decision on the joint support | $r\log N$ |
| [Fixed number of phases](#conditional-order) | Rank $r_j$ during phase $j$ conditional on the completed groups | $\max_j r_j\log N_j$ |
| [Sufficiently many cyclic visits](#cyclic-reductions) | Joint decision rank $r$, largest projected group rank $h$, visits $m$ per group | $h\log N+(r-h)\log m$ |
| [Integer sums and separating queries](#resolution-between-visits), $m\ge2$ | Joint and largest group span dimensions $r,h$, visit length $B=N/m$ | $r\log N-(r-h)\log(1+\gamma B)$ |
| [One residual test](#one-residual-test) after scalar reductions | Largest packing $W$ of slopes and offsets perpendicular to them | $\log N+\log W$ |
| [Quadratic score and one residual](#quadratic-decisions) | Phase exponent $s$ and zero-slope test $j$, $Q=1/\gamma$ | $\log N+s\log Q+j\log(1+\log Q)$ |
| [Nonlinear graph with matching bounds](#moving-decision-boundaries) | $k$ active directions and $r$ past parameters exposed at the peak phase | $k\log N+r\log Q$ |

The first three rows hold at sufficiently small **fixed** positive margin
$\gamma$. In each, a finite family of continuous scores must have zero
sets with empty relative interior. The fourth allows shrinking margins
under uniform separation and regularity conditions. The fifth uses
$1/N\le\gamma\le\gamma_0$, a function affine in each input separately
and a slope norm bounded away from zero. The sixth allows squares and
zero slopes under the same margin range and ternary input grid.
The final row uses the same range and a fixed number of ternary vector
groups. It requires both a local lower bound and a matching description
on all legal inputs.

**Where the answers agree**

- At $m=N$, one cycle takes one symbol from each group. Buffering that
  fixed tuple takes constant extra bits. Conversely a tuple can be fed
  to a cyclic controller in order. When only the sum matters, each sum
  symbol can be expanded using any fixed legal decomposition. Both
  descriptions give $r\log N+O_\gamma(1)$.
- At fixed margin, $1+\gamma B$ is within constant factors of $B$.
  Substitution in the fourth row recovers the third wherever both sets
  of hypotheses hold and the ranks coincide.
- In the last row a fixed margin makes $W$ bounded. One scalar counter
  then suffices up to constant extra bits. At increasing accuracy the
  [sum of products](#one-residual-test) separates orders tied by the
  fixed-margin coefficient. Removing the residual can even make the
  answer constant. A graph drawing alone cannot determine the bound.

These comparisons check consistency of the derivations. Exact finite
widths, work per update and the cost of making a different order available
remain separate questions. See [limits and counterexamples](limitations.md).

## Graph

[Successive cuts](../notes/core/decision-memory-across-cuts.pdf) · [Proof](../notes/core/decision-memory-across-cuts.tex)

A valid summary must both permit a legal final answer and support each
future update. The two-cut construction makes the penalty for minimizing
the cuts independently arbitrarily large. Under additional regularity
hypotheses the same note gives simultaneous leading bounds. This distinction
motivates looking for a matrix case with an explicit causal construction.

## Observation

[Work before storage](../notes/core/observation-work-and-bits.pdf) · [Proof](../notes/core/observation-work-and-bits.tex)

Take the maximum of zero and $n$ coordinates in the continuous cube
$[-1,1]^n$, with the single fixed threshold and margin specified in the note.
Allow affine maps, nonlinear gates whose direct input rows span at most
$w<n$ dimensions, and parallel interval fields. Exactly $n-w$ stored bits
are needed in that model. A direction invisible to the gates forces enough
fields to distinguish threshold crossings. Pairwise maxima and threshold
bits attain the bound. The parameter $w$ measures rank, not hardware ticks.

## Matrix memory

[Threshold profile](../notes/core/matrix-threshold-memory-profile.pdf) · [Proof](../notes/core/matrix-threshold-memory-profile.tex)

Write a matrix result as $Ax+By$ with prefix $x$ and future $y$. Require
acceptance up to Euclidean radius $r$ and rejection above $r+g$. In the
[graph convention](foundations.md#common-futures) this sets $u=r+g$.
The radius stays fixed as $g$ shrinks. For a fixed finite order, independent
compact convex block domains containing a neighborhood of zero, arbitrary
deterministic updates and no reread, the minimum at each cut is

$$
b(g)=k\log_2(1/g)+O(1).
$$

One causal encoder attains the leading terms together. The projection of
the prefix onto the future span has dimension $\operatorname{rank}(A^\top B)$.
Its orthogonal remainder can contribute one extra length. The coefficient
also depends on reachable crossings. A constant test or an absent future
span gives zero. With a one-dimensional future, one projected dimension
and a nontrivial remainder, the second dimension counts only when both
crossings can be reached in the interior as specified in the proof.
[Finite input grids](../notes/supporting/two-resolutions-of-matrix-decisions.pdf)
require a separate analysis.

## Order

[Order and receiver](../notes/core/matrix-order-and-vector-receiver.pdf) · [Proof](../notes/core/matrix-order-and-vector-receiver.tex)

For $T$ repetitions of each of $d$ basis vectors, permute the operands
together. The exact product stays fixed. The following entries are
asymptotic **peak state counts** up to factors depending on fixed $d$.
Take the binary logarithm and round up for fixed-width bits.

| Test at radius 1/4 | Interleaved coordinates | Grouped coordinates |
|---|---|---|
| Maximum absolute coordinate | $(T^2/g)^d$ | $T^2/g$ |
| Euclidean length | $(T^2/g)^d$ | $T^2/g^2$ |

Here $d\ge2$, $T\ge8$ is divisible by four, $0<g\le1/32$ and each input
ranges independently over $[-1,1]$. Grouping lets a completed coordinate
contribute to a downstream reduction. The bound assumes the chosen order
is supplied. Reordering a live tensor can cost storage and time.

## Roundoff

[Retained directions](../notes/core/retained-directions-and-roundoff.pdf) · [Proof](../notes/core/retained-directions-and-roundoff.tex)

Fix the update that rounds retained projected coordinates to a uniform
nearest grid and keeps discarded squared length exactly. For inputs in
the Euclidean unit ball, two constructed matrix families match in the
singular values of every prefix–suffix cross block. Yet the largest safe
grid steps scale as $g/\sqrt{T}$ and $g/T$ for small margins. Alignment
across updates changes how errors combine. This comparison constrains
that update only. The next comparison changes the accounting to include
all persistent state and allows a different update.

## Optimal memory

[Interaction duration and panel choice](../notes/core/optimal-memory-and-interaction-duration.pdf) · [Proof](../notes/core/optimal-memory-and-interaction-duration.tex)

Reuse the two matrix families above. A controller sees $T$ real scalars
once, with squared input norm at most one. Test the output norm at radius
$1/2$ with margin $g$. Permit arbitrary deterministic updates and charge
every bit retained between scalars. For sufficiently large $T$ and small
positive $g$, the optimal peak counts are as follows.

| Required decision | Peak states, up to constant factors |
|---|---|
| Only neighboring coordinates interact | $T/g^2$ |
| Earlier coordinates keep interacting with the suffix | $T^2/g^2$ |
| A bit selects one of these two panels before input | $T^2/g^2$ |
| That bit first arrives after the shared input | $T^3/g^4$ |

In the adjacent case, a large recent input consumes more of the bounded
input energy. The encoder can then spend more absolute rounding error on
the energy register. The resulting scale-dependent fields include their
metadata. For the lower bounds, histories sharing a state must continue
to permit a common answer. Following their uncertainty over many cuts
shows that a late selector can force essentially the sum of the two bit
budgets even though only one answer is needed.

For a known disclosure time after $k$ scalars, the
[partial deadline bound](../notes/supporting/partial-panel-deadlines.pdf)
identifies two ways to keep the early order of memory.
The joint state fits when $k^3\le T^2g^2$. Alternatively, when $k$ is below
a small constant times $Tg^2$, the weak interactions accumulated since the
first scalar can be omitted within the margin. Keep the first contribution
and the sum of squares. For $k\ge4$ above a sufficiently large multiple of
$Tg^2$ the peak has order $T^2/g^2+k^3/g^4$. At comparable delays the
exact transition remains open when these terms differ in order.
See the [derivation](../notes/supporting/partial-panel-deadlines.tex)
for the first three cuts and the assumptions inherited from the matrix pair.

The result also transfers to an orthogonal residual followed by RMS
normalization with the transformed thresholds in the proof. A rotation
that makes the tests identical removes the late-choice penalty. The bounds
concern persistent bits. They leave the cost of field packing, coefficient
access and achievable throughput open.

## Public hints

[Receiver and hint timing](../notes/core/receiver-and-hint-timing.pdf) · [Proof](../notes/core/receiver-and-hint-timing.tex)

For a separate class of graphs, independent input blocks contribute to a
common sum scaled by $1/T$. A sequence of public messages narrows the possible
panels. At a node with deadline $k$, stack the linear projections that its
remaining downstream operations can distinguish. Let $r$ be their joint rank.
With input grid step $1/N$ and decision margin $g$, that node contributes
a state count of order

$$
\left(1+\min\{kN,k^2/(Tg)\}\right)^r
$$

when $k$ exceeds a sufficiently large constant times $Tg$. Take the maximum
over the nodes, including the final receivers. Deadlines below a sufficiently
small multiple of $Tg$ can be skipped. The constants leave an intermediate
range unresolved. On continuous inputs omit the $kN$ term.

This result assumes a fixed disclosure tree, independent future requests,
Lipschitz losses and reachable common continuations exposing projection gaps.
Finite inputs also require rational row spaces. Centering can remove a
direction, and restricting the residual can remove the distinguishing
continuations. The [finite example](applications.md#panel-hints) resolves a
rank tie by counting exact answers. The quadratic-energy families in the
[preceding result](#optimal-memory) require their own analysis.

## Activation-dependent routing

[Which comparisons survive normalization?](../notes/core/activation-dependent-routing.pdf) · [Proof](../notes/core/activation-dependent-routing.tex)

Replace the [public choice](#public-hints) by a comparison inside the graph.
After $k$ blocks the largest of $p$ contrast sums wins, with a secondary
sum breaking ties. LayerNorm removes the common shift from the numerical
output. Its role in selection survives if tied contrasts can drift apart.

Draw an edge between branches whose subsequent increments can differ by
more than the decision band $b$. With full independent prefix support and
a late residual that can expose the threshold, retaining all contrast sums
and only within-group secondary differences works exactly when no edge
crosses groups. A spanning forest supplies the needed comparisons.

For fixed $p$, binary contrast updates, ternary secondary updates, at most
$k$ further blocks and $0\le b\le\lfloor k/10\rfloor/(4p)$, suppose each
edge can separate in either direction. If there are $c$ connected components,
the optimal deterministic peak state takes

$$
(2p-c)\log_2 k+O_p(1)\quad\text{bits}.
$$

The lower bound counts distinguishable differences and the cost of updating
a common sum in each component over time. It covers arbitrary joint encoders.
For one-sided differences, using only two-way edges gives a lower bound
and using all edges gives an upper bound. The [finite tests](applications.md#activation-routing)
separate the cost of producing a hint from the cost of using it.

## Directed margins

[Joint state and directed margins](../notes/core/joint-state-and-directed-margins.pdf) · [Proof](../notes/core/joint-state-and-directed-margins.tex)

The [difference graph](#activation-dependent-routing) leaves a gap for
one-sided updates. For two branches let $g$ and $\ell$ be the maximum
and minimum legal differences $U_0-U_1$ after selection. Orient the
branches so $g>b$. With $R=\lfloor k/10\rfloor\ge1$ and integer band
$0\le b\le R/4$, define

$$
E=g-b,\qquad H=\max(0,\min(b,b+\ell)),\qquad Q=1+\lfloor H/E\rfloor .
$$

At the cuts used in the proof, two distinct comparison keys sharing a
state require an offset of at least $E$ in the accumulated contrast.
The total offset across keys cannot exceed $H$. Thus one state serves
at most $Q$ keys. Counting the states needed over time for each key
gives a lower bound. Combining one contrast with the secondary difference
in the same integer gives a matching update. The minimum peak count is
$\Theta(k^3/Q)$ for the final decision.

For $k=100s$, $b=s$ and $L=s+1$, allowing either branch to gain $L$
over the other gives cubic growth. Allowing only branch zero to gain
$L$ or both to stay equal gives quadratic growth. Requiring the exact
route or maintaining independent encoders restores cubic growth.
This concerns a worst-case decision over specified inputs. It does
not estimate savings on a trained graph.

## Joint compatibility

[Can a single streaming state serve several downstream responses?](../notes/core/joint-compatibility-of-receiver-responses.pdf) · [Proof](../notes/core/joint-compatibility-of-receiver-responses.tex)

Change the schedule of the [two-branch problem](#directed-margins).
The key $i$ arrives first. A level $h$ accumulates over $R$ steps, then
a context $w$ determines the response $F_i(w)$. The decision tests
$h+F_i(w)$ plus a late residual. The response can include nonlinear
operations, provided the accumulated level enters additively.

For each ordered pair compute $D_{ij}=\max_w(F_i(w)-F_j(w))$.
Shifts $a_i$ under a common label must satisfy
$a_j\ge a_i+D_{ij}-b$ at tolerance $b$. The classical cycle condition
says they exist exactly when every directed cycle has average excess
at most $b$. The shifts then give an encoding that retains the group
and the level minus its shift. Counting how many keys one state can
serve over time gives the complementary memory bound.

With $n$ keys, the largest tolerance needed across pairs can understate
the joint tolerance by a factor of $2(1-1/n)$ before integer rounding.
The proof gives a sharp matrix example. Two families have the same
optimal tolerance $n$ for every pair. At that tolerance one permits
all keys to share a counter and the other permits at most two per
state. For $R\ge8n$ their peak state counts are $\Theta(R)$ and
$\Theta(Rn)$ respectively. The counterexample concerns offsets chosen
separately for each pair. With fixed offsets, testing every pair suffices.

## Monotone receivers

[How a nonlinear receiver determines memory during a reduction](../notes/core/monotone-receivers-and-streaming-memory.pdf) · [Proof](../notes/core/monotone-receivers-and-streaming-memory.tex)

Put the sum inside a nonlinear operation. Consider $N$ binary inputs and
a downstream test that forces acceptance at low totals and rejection at
high totals. A late context can change the thresholds. Record a pair
$(x,y)$ in $D$ if some common context forces opposite answers at totals
$x$ and $N-y$. The conflict region $D$ is downward closed.

For each downward closed cover $E$ of $D$ in the nonnegative integer
triangle $x+y<N$, count the minimal points $c(E)$ of its complement.
Let $P$ be the smallest possible maximum of $c(E)$ and $|E|/N$.
The optimal deterministic peak state count $S$ satisfies

$$
P\le S\le18P .
$$

Each state can exclude at most one new grid point per input. Conversely,
a schedule for adding points gives an update rule. The proof constructs
a schedule and gives a recurrence for selecting a cover. A clipped log
ratio and a square conflict region show why area alone can miss an
unbounded memory cost.

For $N$ divisible by four, apply ReLU to the sum minus $N/4$. Accept
at zero and reject at outputs at least $N/2$. Every isolated cut needs
at most one bit with access to the entire prefix. Over the whole stream
the optimum is $\log_2 N+O(1)$ bits. Exact blocks of $B$ terms reduce
the boundary cost to $\log_2(N/B)+O(1)$ bits for $B$ dividing $N$.
This excludes the block adder. For several keys the note gives an exact
interval update test. The area bound applies to the single-count case.

## Normalization context

[When does learning the normalization context earlier save memory?](../notes/supporting/context-timing-and-normalized-reductions.pdf) · [Proof](../notes/supporting/context-timing-and-normalized-reductions.tex)

Keep the binary reduction and [monotone test](#monotone-receivers).
A public parameter is available either throughout the stream or only
at the final query. With $m$ parameters, the largest possible ratio of
late to early peak state counts is of order $\min(m,1+\log N)$.
The late controller must handle the union of the conflict regions.
Rectangles spanning different scales attain the bound.

For a single nonnegative coordinate of RMSNorm, absorb the other
coordinates and the stabilizer into a positive side norm $z$.
After a fixed rescaling the score for total $s$ is
$s/\sqrt{s^2+z^2}$. The threshold remains late in both cases.
For any set of legal side norms and any common ambiguity band, two
rectangles cover the union of conflicts with area bounded by a constant
times the largest individual area. Consequently early disclosure saves
at most a constant number of bits in the worst case.

The range of legal inputs can matter much more. At fixed score tolerance
strictly between zero and one and $0<z\le Z$, both state counts are
$\Theta(1+\min(N,Z))$, with constants depending on the tolerance.
This is a storage bound for a single coordinate in real arithmetic.

## Decision directions

[What must survive a shared matrix input?](../notes/core/shared-inputs-and-decision-directions.pdf) · [Proof](../notes/core/shared-inputs-and-decision-directions.tex)

At each of $N$ steps a vector comes from the same finite alphabet.
Every sequence is legal. A finite set of late queries tests continuous
scores on the mean. Assume each zero set has empty relative interior.
A direction is invisible if no chord parallel to it in the convex input
support has strictly opposite scores under a common query. Such directions
form a subspace $K$. Write $D$ for the linear forms vanishing on $K$.

For a sufficiently small fixed positive decision margin the optimum
takes $r\log_2 N+O(1)$ bits, where $r=\dim D$. If a label must certify
all combinations admitted by a finite menu of linear intervals within
the convex support, replace $r$ by the smallest number of menu forms
whose span contains $D$. This counts directions after restriction to
the joint support. The lower bound allows joint encoding at every update.
The leading coefficient can be restored by adding a basis for the
directions missing from the span of menu forms already in $D$.

On the binary square, a threshold on the row difference has coefficient
one for the decision and two for coordinate interval certification.
For a [normalized coordinate](#normalization-context) with both rows
accumulated, the tested curved boundary gives coefficient two on the
square and one when both rows read the same input. Each row has the
same marginal range in both examples. The plateaus, horizons and
changing margins outside the theorem require separate analysis.

## Cyclic reductions

[How often must a reduction return to the same group?](../notes/supporting/memory-under-cyclic-reductions.pdf) · [Proof](../notes/supporting/memory-under-cyclic-reductions.tex)

Let each group supply $N$ symbols over $m$ visits, with $N/m$ consecutive
fresh symbols per visit. Keep the [decision directions](#decision-directions)
of the total of the group means. Their joint rank is $r$. Project the
variation of each group onto those directions and take the largest
resulting rank $h$. For a sufficiently small fixed positive margin and
sufficiently many cycles the optimal state cost is

$$
h\log_2 N+(r-h)\log_2 m+O(1)\quad\text{bits}.
$$

An encoder can use a coarse total across visits and a finer accumulator
for the active group. The lower bound charges uncertainty accumulated
while each group waits for its next update. It allows arbitrary recoding.

With one visit, order can change the exponent. For a scalar gate $x$
and a $d$-component vector $y$, test the sign of a polynomial in $x$
whose coefficients are $y$. Reading the complete gate first takes
$\Theta(N)$ states. Reading the vector first or splitting both groups
over two cycles takes $\Theta(N^d)$ for fixed $d\ge2$. The same
inputs and output test apply throughout.

## Conditional order

[Which reduction should be completed first?](../notes/core/conditional-dimensions-and-input-order.pdf) · [Proof](../notes/core/conditional-dimensions-and-input-order.tex)

For a fixed number of groups, let $N_j$ be the length of group $j$.
Each group supplies a mean of symbols from a finite alphabet. All
combinations are legal. A continuous score of these means determines
the answer at a sufficiently small fixed positive margin. Every zero
set must have empty relative interior.

After the groups in $A$ have arrived, fix their means and compute the
[decision dimension](#decision-directions) of the current group $j$,
allowing all later means and queries as common continuations. Let
$r_j(A)$ be the largest such rank over prefixes on which the remaining
zero sets have empty relative interior. As all lengths grow, the optimal
peak cost for order $\pi$ is

$$
\max_j r_j(A_j(\pi))\log_2 N_j+O(1)\quad\text{bits},
$$

where $A_j(\pi)$ is the set completed before $j$. The upper bound
requires only a finite set of representatives of earlier means at
fixed tolerance. A careless representative can turn a forced sign
into a zero, as in $(x-z)^2(y-1/2)$ when the stored value of $x$
equals the later $z$. The proof preserves open regions where the
opposite sign cannot occur.

More completed groups cannot increase the conditional rank. For freely
permutable groups, choosing a remaining group of least current
$r_j(A)\log_2 N_j$ minimizes the displayed leading term. The constants
can depend on the margin and number of groups. A growing number of
visits needs the [cyclic argument](#cyclic-reductions).

## Resolution between visits

[When does tighter accuracy erase the memory benefit of grouping?](../notes/supporting/resolution-and-return-frequency.pdf) · [Proof](../notes/supporting/resolution-and-return-frequency.tex)

The [fixed-margin law](#cyclic-reductions) hides constants that can grow
when the margin shrinks. For a uniform bound take fixed finite integer
alphabets containing zero and all combinations of inputs. Assume uniformly
Lipschitz scores and late queries that force opposite answers whenever the
mean vectors differ by more than a constant times the margin $\gamma$.
A late threshold on any requested coordinate is one such interface.

For $m\ge2$ visits of length $B=N/m$ per group, let $r$ be the dimension
of the combined input span and $h$ the largest individual group dimension.
At sufficiently small positive margins, including margins varying with $N$,
the optimal peak cost is

$$
r\log_2 N-(r-h)\log_2(1+\gamma B)+O(1)\quad\text{bits}.
$$

The upper bound rounds the accumulated vector at visit boundaries.
Integer residues within a visit vary only along the active directions.
The lower bound counts how far inactive directions can drift while
another group updates. At bounded $\gamma B$, grouping saves at most
a constant number of bits compared with exact sums. For one visit the
cumulative span at each group matters. Two orders tied at fixed margin
can then have different exponents as the margin shrinks.

A controller facing one fixed nonlinear test may lack the separating
queries. The [conditional dimensions](#conditional-order) address that
case at fixed margin and a fixed number of phases.

## One residual test

[What can share the running counter?](../notes/supporting/memory-of-future-responses.pdf) · [Proof](../notes/supporting/memory-of-future-responses.tex)

A fixed number of scalar means arrive in separate groups of $N$ ternary
symbols each. Compare $H$, affine in each mean separately and bounded in
magnitude by $1/2$, with one last ternary mean $z$. The only score is
$H-z$. For a given past, tabulate $H$ at the vertices of the remaining
inputs as $b+t d$, where $t$ is the current mean. Assume the norm of
the slope vector $d$ is uniformly bounded below by a positive constant.

A component of $b$ parallel to $d$ can become an initial offset of the
counter for $t$. Keep the slope and the perpendicular component of $b$.
For each phase count the largest number of such pairs more than $\gamma$
apart in Euclidean distance. Let $W$ be the maximum count over phases.
For $1/N\le\gamma\le\gamma_0$ with sufficiently small fixed $\gamma_0$,
the optimal peak cost is $\log_2 N+\log_2 W+O(1)$ bits. A common suffix
of either sign exposes differing slopes, and the final residual turns
a response difference into opposite decisions. Counting across cuts
forces the extra factor $N$ in the number of states.

For $H=\sum_{i=1}^{k}(2+x_i)(2+y_i)/(18k)$, let $w$ be the largest
number of pairs with only one input completed. Then $W=\Theta(\gamma^{-w})$.
Reading partners consecutively gives $w=1$. Reading all first factors
before any partners gives $w=k$. For a scaled additive sum all orders
have $W=1$. At fixed margin all these cases agree with the
[conditional dimension bound](#conditional-order). This proof needs
neither independent queries on past coordinates nor a cost model for
transition logic. Its constants can grow with the number of groups.

## Quadratic decisions

[How much memory does a quadratic decision require?](../notes/core/quadratic-decisions-and-vanishing-slopes.pdf) · [Proof](../notes/core/quadratic-decisions-and-vanishing-slopes.tex)

Consider $H-z$ with a fixed quadratic or lower-degree $H$ bounded in
magnitude by $1/2$. Each input, including the independent final $z$,
is the mean of a separate group of $N$ ternary symbols. At tolerance
$1/N\le\gamma\le\gamma_0$, write $Q=1/\gamma$. Each phase contributes
a pair $(s,j)$. Take the lexicographic maximum, including $(0,0)$ for
the final comparison. Optimal peak states have order

$$
N Q^s (1+\log Q)^j .
$$

A square or interaction with a future input fixes a way to shift the
current counter. Count independent affine coefficients remaining after
that shift, plus one if the scalar offset still varies at fixed coefficients.
With only a scalar slope, count the rank of the slope and the coefficients
of future inputs. Here $j=1$ precisely when a nonconstant slope reaches
zero, the zero slice retains the full remaining rank and an independent
offset varies on that slice. Otherwise $j=0$. Each scale of small slopes
can require a different set of states because the counter absorbs less
offset as the slope decreases.

For $H=(a+xt+ty)/6$ the orders $x,a,t,y$ and $x,t,a,y$ both have
real cut ranks $1,1,1$. Their peak pairs are $(2,0)$ and $(1,1)$.
Only the first must keep the independent offset $a$ while the effect of
$t$ still depends on $y$. This distinction also separates the bit budget
from [exact algebraic width](../literature/papers/2025-ramya-roabp-order.md).
The proof gives a subset recurrence for choosing the order. It does
not charge transitions or price the rearrangement of operands.

## Moving decision boundaries

[What can the rest of a tensor graph distinguish?](../notes/core/decision-boundaries-and-streaming-memory.pdf) · [Proof](../notes/core/decision-boundaries-and-streaming-memory.tex)

Choose a phase and vary the remaining inputs in ways available to both
histories. Each such choice may expose a threshold in a later scalar.
If those thresholds move independently with $r$ past parameters and
$k$ active partial sums on one regular patch, the controller needs at
least order $N^k Q^r$ states, $Q=1/\gamma$. Each independent past
parameter needs resolution proportional to the margin. Active sums
must survive repeated updates, which can require full counters.

For an upper bound find a representation of each remaining response
by a bounded summary and a shift of fixed lattice counters. One patch
suffices for the lower bound. The representation must cover the whole
domain. When these tests match, they give the optimal order. Cases
where [many scales contribute](#quadratic-decisions) need a separate proof.

For $\|au+Bt\|^2/C-z$ read scalar $u$, vector $t$ and scalar $z$ in
that order. Scale the square into $[0,1/2]$. For rational $B$ of rank
$k\ge1$ the cost is $\Theta(N^k)$ states if $a$ lies in its column
space and $\Theta(N^k Q)$ otherwise. Only the squared length of the
orthogonal component must survive separately.

For the idealized normalizations in the proof, take at least five
scalar groups. An independent comparison input comes last where used.
All entries are tight asymptotic orders of peak states.

| Required decision | Selected coordinate first | Selected coordinate last before comparator |
|---|---|---|
| RMS normalized coordinate versus independent input | $NQ^2$ | $NQ$ |
| Centered normalized coordinate versus independent input | $NQ^3$ | $NQ^2$ |
| Compare two coordinates sharing either denominator | $N$ | $N$ |

With the selected coordinate first, replacing the independent input
in the RMS example by the constant $1/2$ gives $\Theta(NQ)$ states.
Every probe in that proof uses a remaining network input. These are
bounds for the stated decisions on ideal arithmetic. They give no
measured bit allocation or cycle count on a trained network.

## Finite product bounds

[How many unfinished products can a counter support?](../notes/supporting/finite-memory-bounds-for-open-products.pdf) · [Proof](../notes/supporting/finite-memory-bounds-for-open-products.tex)

For the [shifted product family](#one-residual-test), take four pairs,
$N=2^{16}$ and $\gamma=1/N$. When all first factors come first,
any controller needs **at least 45 bits**. When partners arrive together
in consecutive groups, **40 bits suffice**. Each statement concerns
fixed-width persistent state for the same final comparison. Neither
number is an estimate of silicon area.

The proof bounds the spacing of possible first factors by changing
one future partner at a time. At each closing phase the upper construction
initializes the counter with the running total divided by a stored factor.
That factor lies in $[1,3]$. The argument bypasses the response table
and uses the earlier moving-minimum principle. This is a second analytic
derivation, with no numerical validation claimed.

## Parallel counts

[How many parallel counts need full counters?](../notes/supporting/parallel-counting-and-tolerance.pdf) · [Proof](../notes/supporting/parallel-counting-and-tolerance.tex)

At each of $n$ positions all $k$ binary coordinates arrive together.
Require all counts at the end with worst-case additive errors $\delta_i n$,
where $0\le\delta_i\le1/2$. For fixed parameters write
$A=\sum_i(1-2\delta_i)$. When $A$ is nonintegral the optimal peak
number of deterministic states is $\Theta(n^{\lceil A\rceil})$.
A schedule counts selected intervals exactly, rounds completed pieces
and substitutes midpoints for the rest. The lower bound counts how
many coordinates must simultaneously match a state minimum. Integer
$A$ with fractional observation requirements can leave a one-power gap.

For $k=2$, $n=12m$ and error $n/3$, count the first coordinate in
the first half and round its count to the nearest of $m,3m,5m$.
Keep that label and count the second coordinate in the second half.
Add $3m$ to each estimate for its ignored half. The worst errors are
$4m$ and $3m$ with at most $3(6m+1)$ states. This contradicts the
stronger quadratic width proposed as a question in [Wang's preprint,
Open Problem 5.7](../literature/papers/2024-wang-approximate-counting.md).
It is consistent with the paper's proved lower bound. Priority for
this observation has not been established.

This contract is also equivalent to supporting any terminal coordinate
and threshold with the strict conventions in the proof. A fixed nonlinear
test may expose fewer distinctions. The known horizon and size of the
tolerances are essential to the schedule.

## Commitment and fallback

[Can a precision decision be made in time and still be executed?](../notes/core/precision-commitment-and-fallback-memory.pdf) · [Proof](../notes/core/precision-commitment-and-fallback-memory.tex)

For a late decision, each continuation may have its own legal answer.
At commitment one action must work for all remaining continuations.
Suppose the score is $H(x)-\sum_i z_i/N$, with $|H|\le1/4$ and
independent ternary symbols $z_i$. At margin $\gamma$ both sufficiently
safe admissions and sufficiently unsafe rejections are mandatory.
If a fraction $\rho$ of the symbols is still unseen, the effective
margin at commitment is exactly $\gamma-\rho$. When $H=0$ is attainable,
$\rho\ge\gamma$ makes the contract impossible even with all past data.
At $N=1024$ and $\gamma=1/512$ this separates two missing symbols from
one. Allowing unconditional wide fallback changes impossibility into
a loss of opportunities to admit the narrow path.

For small positive effective margin, suppose rejection requires one
of $M$ distinct payloads from the primary input without rereading it.
If $U$ is the peak state count needed to prepare a sufficient primary
label, optimal peak state over both streams is $\Theta(\max\{U,NM\})$.
A possible rejection keeps payloads distinct while the budget itself
requires a running counter.

For a matrix error $Y=au+Bt$ use $H=\|Y\|^2/C$ scaled into $[0,1/4]$,
fixed rational coefficients, rank $k\ge1$ of $B$ and $e=1$ if $a$ is
outside its column space, zero otherwise. Scalar $u$ and $d$-vector $t$
come from separate groups of $N$ ternary steps. Put
$Q=\min(N,1/(\gamma-\rho))$. The proof realizes this comparison as a
squared error test on a pair of quantized branches.

| Output required on rejection | Optimal peak states |
|---|---|
| Action alone | $\Theta(N^k Q^e)$ |
| Exact primary product | $\Theta(N^{k+e+1})$ |
| Every original primary symbol | $\Theta(N\,3^{(1+d)N})$ |

The last row is linear in input length when measured in bits. The
middle row may involve computing a reference product. These are three
different execution requirements. They confer no measured speedup.

## Last read

[When can a vector consumer read the matrix pipeline's working storage in place?](../notes/supporting/reuse-between-matrix-and-vector-stages.pdf) · [Proof](../notes/supporting/reuse-between-matrix-and-vector-stages.tex)

The [fallback question](#commitment-and-fallback) determines which information
has to remain available. Once its representation is fixed, every reader of
a particular address gives a deadline for safe reuse. Include fallback reads
and transfers. A later operation on a different buffer can still interfere
by sharing a service unit.

For $B$ tiles, $k$ matrix issues per plane per tile and a dedicated
in-order consumer taking $q$ ticks per pair, the working pair can serve as
the completed pair when $Bk\ge 1+q+(B-1)(q-1)$. This uses a one-tick
closing update, initially idle service and the unbuffered weight-major
order in the proof. Consecutive arrivals attain the bound. Read conflicts
between different addresses require a separate check. See the
[convolution application](applications.md#in-place-inverse).
