# A lifetime contract for matrix result storage

[Dissertation map](README.md) · [Graph and service bounds](SERVICE.md) · [Plan](PLAN.md)

An alternative [producer-order decision](derivations/producer-order-decision.md)
applies when an unfinished matrix window has to keep earlier vector
results. It requires a comparison of both adjacent operators before
assigning a hardware benefit.

## Candidate hardware and compiler choice

The candidate is a result-memory interface that lets the compiler
reuse a slot across an FP32 partial-state reload and a final result
write, with ownership changed at the last actual read. It targets
local, compute-intensive graphs with short matrix and vector
pipelines and a small set of recurring consumer patterns. The
first version uses the original matrix issue granularity and result
width. It does not move programmed weights into result banks or
make a claim about unsupported integer execution modes.

The compiler supplies a placement and the ordering between reload,
reuse and the following result drain. The implementation enforces
the corresponding dependencies at its ports. A constant reader set
can use a static schedule. If the reader set is selected at runtime,
the sufficient information must be available before a slot is
granted, or the compiled conservative placement stays in use. The
receiver's numerical contract remains part of admission; a compressed
or projected state may request fewer bytes only after that contract
has been independently checked.

The architectural question is whether relaxing a fixed partition
creates a useful configuration that a compiler on the original
device cannot already realize. If the existing interface can issue
the same read and write orders at one address, the saving comes
from a software mapping. Hardware changes are worth testing when
an existing fixed reservation, addressing rule or read-completion
dependency prevents the witnessed placement. The experiment must
compare that obstruction under the original ISA to the cost of
removing it. Neither pointer aliasing by itself nor the existence
of a putative new instruction establishes novelty.

## From graph obligations to one storage prediction

For a fixed execution on each graph in a separately run family,
let $n_i(g,t)$ count live equal-sized slots of role $i$ at time $t$.
Assume roles may use any slot within a common bank, claims are
half-open intervals, and each object's demand is an integer
number of separate slots. Include reserved destinations, pending
copies, scratch and values needed for recovery. In a split design
with independently sized fixed role partitions the minimum total
is
$$
B_{\rm split}=\sum_i\max_{g,t} n_i(g,t).
$$
A shared bank with unrestricted placement needs
$$
B_{\rm shared}=\max_{g,t}\sum_i n_i(g,t).
$$
Both quantities count slots, and common unavoidable constants can
be added separately. The formulas give lower bounds from simultaneous
demand. They are attained in their placement models: give each
required slot its own lifetime interval and assign a free slot at
its start. The peak bound guarantees availability. For a graph
family reuse the compiled placement across successive executions,
so only the largest peak matters. Variable-size contiguous records,
bank affinity and accesses requiring distinct slots on particular
ports can invalidate this sufficiency; the counts remain a screen.

The difference is zero if all role maxima can occur together. An
overlap introduced by an additional exact reader can remove the
gain without any change in arithmetic. A transform or lower-bit
format can change both role widths and their intervals. Count its
full [conversion peak](METHODS.md#peak-during-a-change-of-representation)
and [feedback path](SERVICE.md#partial-sums-near-the-matrix-array).
Thus quantization, placement and tiling participate in one
architecture decision: which constraints remain after the receiving
operations, knowledge and last-read times have been taken into
account. On a bank where the placed time certificate fails, compare
extra port service or a stronger fixed route before selecting
new storage.

## A bounded architectural prediction

The [ConvNeXt result lease comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b1c8639679ad9f71b43ca48285192552ac7ea7e/reports/statistics/2026-12-20-convnext-full-panel-feedback/README.md)
supplies one model case. The last reload of one context completes
before the final FP32 result reserves the same space. The next
feedback write already waits for the output drain. At the protected
9,216 / 372,224 model-tick endpoints with DMA 32 B/tick, the
fixed FP32 feedback order needs a 65,536 B feedback bank and a
65,536 B output context if separately reserved, plus 1,024 B
common staging. With the verified ownership transitions the same
order uses 66,560 B, saving 65,536 B at the same reported service
times. Its transfer counts and rounded operations are identical.
This is a stage result under the declared integer-group and FP32
state contract, not an installed-device timing result.

The comparison predicts that an exact static alias should beat
adding a narrow accumulator format for this one-context order
when the only binding limit is the separate role reservation.
The best separately reserved exact plan in the 112 KiB model
already meets the first deadline with a different order, but
finishes at 372,480 ticks. The strong comparison holds *both*
deadlines and includes that reorder. At a looser first deadline,
the complete-K control finishes earlier, which removes the case
for the feedback path. The result therefore does not justify
prescribing reuse in every placement.

A second live context or one delayed reader is the discriminator.
If the final return can overlap with still-live original state,
the single-slot schedule must either delay the return or use more
space. Compare the latest release to the earliest reservation
allowed by both deadlines. Audit real bank access and all extra
result staging. The [SANA feedback replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
already demonstrates a case with multiple live accumulators where
exact reuse improves space but does not permit the proposed 192 KiB
early route at the protected times. Its paid narrow variant also
misses. This supplies a limit, not a native-device validation.

## Tests that could change the design

1. **Existing hardware control.** Check whether the reference
   interface already supports the ConvNeXt address and last-reload
   order without a new fence. A compiler-only witness removes the
   premise for adding a hardware release mechanism.
2. **Live-reader perturbation.** Add a physically required second
   reader or an overlapping context under the same arithmetic and
   deadlines. Calculate the new live lower bound and test a priced
   reorder. If a legal route with one slot meets all deadlines,
   show which presumed overlap it avoids.
3. **Mixed graph and device tradeoff.** Include a rotation of
   weight blocks or a spatial/Winograd alternative only if it can
   keep the same output obligation. Compare the best fixed placement
   and supported lowering with the shared bank under equal installed
   capacity, port resources, and independently specified deadlines.

The current proposal concerns a result-memory interface and a
compiler contract. Its strongest advantage is a stage-level capacity
witness using the archived model. Deployability requires an actual
bank, port and control comparison, and evidence about whether the
overlap pattern recurs in the declared workload family.

## When a new release event can help

The first hardware hypothesis is weakened by existing interfaces.
The [Gemmini ISA and memory description](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#memory-addressing-scheme)
exposes a common accumulator address space for partial sums and
results, chooses overwrite or accumulate on writes, and permits
full accumulator-width reads. Its
[controller dependency rules](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#rob)
already order conflicting commands across controllers. Therefore
a fixed split reservation is not a suitable general baseline.
Where the accesses fit this interface, a compiler can request
reuse subject to the existing hazard semantics. The documentation
does not establish the ConvNeXt arithmetic or timing on Gemmini.
It also does not give the last physical capture time for a
specific overlapping read and write. Scratchpad and accumulator
are distinct memories; ordinary accumulator aliasing does not
share their capacities.

A sharper candidate is to expose the *last capture* earlier than
the completion event available to the existing caller. Hold the
placed event graph and the old and new access ranges fixed.
Let $c$ be the time when the original slot actually ceases to
be needed, including any late reader. Let $d$ be the earliest
old completion event on which the replacement write can legally
depend, with $d\ge c$. Let $e$ be the earliest write time imposed
by all other prerequisites and $W$ the latest write time compatible
with every protected deadline. In an acyclic fixed order, $W$
is the minimum over reachable protected outputs of their deadlines
minus the longest path from that write to the output. Assume the
unaffected deadlines already fit and that the captured value can
live in its allocated destination. A finer event changes the
decision precisely when
$$
\max(e,c)\le W <\max(e,d).
$$
If the interface already exposes a usable event at or before $W$,
use that event. If capture itself is after $W$, a new event
cannot make the alias feasible. Changing the resource order
or adding a capture buffer requires a new time and allocation
witness. A proof for one placement cannot exclude equivalent
software orders elsewhere in the menu.

There is also a causal distinction. Suppose two allowed executions
have identical observations under the old interface at the
deadline: in one the old value has been captured and overwriting
is necessary to meet $W$, while in the other the reader is still
live and overwriting is invalid. If no spare slot, alternative
order or recovery is available, a deterministic dispatcher with
those observations cannot be both safe and timely. A release
signal carrying the already existing dependency state can
distinguish the two. A conservative fixed guarantee on the
capture time can instead suffice. This is the
[common-answer condition](METHODS.md#required-information-with-delayed-readers)
applied to the memory controller.

For the ConvNeXt witness the final reload already finishes before
reuse and the following store already waits for drain. There is
no demonstrated interval in which the old completion is too
late and the actual last capture is early enough. Treat the
archived saving as an exact static baseline. Keep the hardware
hypothesis conditional on a second case with independent
capture and completion times and a resource-bounded deadline.

### Decision on the early release branch

The [Wan last-capture audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/565e9b9db2ef1b30956be643d398928c78451e4a/reports/statistics/2026-12-20-wan-last-capture-release/README.md)
contains a portion that can be retired at tick 2,803 before a tick
2,816 write. Its earlier retirement leaves the peak unchanged.
The tighter 12 KiB paced Winograd case still fails. On the
[direct LTX capture](SERVICE.md#result-for-a-connected-ltx-decoder),
the major difference is eliminating a copy under a stallable
source, rather than demonstrating a gap in an existing ISA
completion event. These records do not supply a priced case for
a new release signal. Defer that hardware hypothesis. Retain the
static scope and return only if a verified timing gap yields an
allocation or deadline gain against the existing-interface control.
Use the [precision observation comparison](ADMISSION.md) for a
separate test of genuinely late information.

## Independent transfer check at an SDXL residual barrier

The [archived SDXL residual tile](https://github.com/Vokerlee/tensor-inference-experiments/blob/03f1dbdef060abdfcb36094d7c2b8e01cda33a48/reports/statistics/2026-12-20-sdxl-shortcut-layer-calendar/README.md)
tests a different physical choice. A dedicated shortcut reader
removes 8,192 ticks of argument-port work in the winning
narrow-DMA cases. With both main-path convolutions using the
same array, the best completed tile remains 658,576 ticks at
a 128 KiB persistent quota and 658,552 ticks at 512 KiB,
with or without the dedicated reader. The alternative early
shortcut placements already available on the shared port
improve over the late-only route. The cost difference in a
single component is therefore insufficient to recommend a port.

There is an architecture restriction that persists beyond the
tile's chosen issue order. In the [shortcut retention model](https://github.com/Vokerlee/tensor-inference-experiments/blob/f4db534a116831a381e0125d49cddf7c96b6b2d3/reports/statistics/2026-12-20-sdxl-shortcut-frontier/README.md)
the second spatial GroupNorm delays the join across the whole
map. Before that barrier, the exact shortcut for a row may
remain resident as a projected value or as its original
activation. Outside the retained arena, the row can be served
by rereading the raw activation or by writing and rereading
the projection. Exclude recomputation, any additional smaller
equivalent representation, and a delayed producer that avoids
creating the row in this interval. Let $n$ be the number of
rows, $s$ the exact projected bytes per row, and $2s$ the
exact raw bytes in the width-halving case. Across the two phases
each nonresident row costs at least $2s$ bytes beyond the
common initial production. A resident projected row costs
$s$ bytes of arena; an exact raw row costs $2s$. Thus even
arbitrary per-row allocation and mixtures of early and late
projection satisfy
$$
B_{\rm transfer}\ge 2s\max\{0,n-\lfloor C/s\rfloor\}
$$
for $C$ bytes available through the whole barrier. The proof
grants all retained rows the smaller projected footprint. It does
not assume equal allocation across cohorts or the worst placement
order. It ignores port and matrix contention during projection.
The chosen time interval must cover both the writes and the
later reads that are counted.

For the archived K512/N256 shape with BF16 output,
$n=262{,}144$ and $s=512$ B. Even giving the shortcut all 64 MiB
permits at most 131,072 projected rows to remain resident.
At least 128 MiB of backing transfer is then necessary under
these alternatives. At 32 B/tick, this is at least 4,194,304
ticks of demand on that modeled backing resource across the
whole map. This is a work lower bound, not a measured
whole-layer time. Any other values sharing the arena reduce its
available $C$. The dedicate-reader option only changes the local
argument path, so it leaves this lower bound unchanged. A
representation no larger than 256 B per row would be necessary
to retain the entire projection within 64 MiB even before
metadata or other reservations. Representability at that width
has not been established for the archived branch.

This transfer has the same proof structure as the SANA
[compulsory-work cut](SERVICE.md#deriving-simultaneous-state-from-a-protected-deadline),
but a different binding mechanism. The SDXL live set comes from
a shared numerical barrier across rows. The SANA live set is
forced by how much matrix work fits after the input becomes
available. A local port improvement is plausible only where
it changes the priced complete schedule and leaves the relevant
cut constraints satisfiable. For this SDXL scope the strongest
recorded control rejects the dedicated reader as a standalone
recommendation. Test a new representation, a genuine change to
the normalization dependency, or a separately achieved release
only if it can change that joint comparison at the same
residual accuracy. A rewrite that changes the normalization
result or introduces an extra uncopied source is a different
contract.

## When a late normalized value can replace shortcut storage

Let a vector $x\in\mathbb R^n$ be the raw shortcut input and
$W$ its fixed linear receiver. Suppose a separately required
late branch already produces the exact pre-affine normalized
vector $z=(x-\mu\mathbf 1)/s$, where $\mu$ is the mean and
$s=\sqrt{n^{-1}\|x-\mu\mathbf 1\|_2^2+\varepsilon}>0$.
Then
$$
Wx=sWz+\mu W\mathbf 1.
$$
This is a sufficient record consisting of the available vector
and two scalars, provided those scalars are represented exactly.
The reconstruction can serve the original receiver by rebuilding
$x$, or use the displayed identity in exact arithmetic. The
identity alone does not establish bitwise equality when it
reorders operations at finite precision.

For $\varepsilon=0$, a fixed feasible $z$ leaves the mean and
positive scale free. On a domain containing an open set of
both parameters, the minimum number of additional real linear
fields in $(\mu,s)$ is $\operatorname{rank}[W\mathbf 1,Wz]$.
Indeed, a sufficient linear summary must distinguish any two
parameters with different projected outputs, so its kernel is
contained in the kernel of this two-column matrix. Coordinates
in a basis of its image attain the rank. This is a dimension
result. It gives no bit count on a finite hardware alphabet.

For $\varepsilon>0$, exact $z$ determines $s$ through
$s^2=\varepsilon/(1-\|z\|_2^2/n)$. Only the shift can remain
unresolved in this exact model, and it is irrelevant when
$W\mathbf 1=0$. The inverse is sensitive near unit average
squared norm. The rounded normalized vector can discard scale
entirely. For instance, take $n=2$, $\varepsilon=1$ and
$x=(a,-a)$ for $a=16$ or $32$. In both cases each normalized
magnitude lies strictly between $511/512$ and $1$, so BF16
round-to-nearest gives the same $(1,-1)$. Both means are zero.
For an identity receiver any common reconstruction has Euclidean
error at least $8\sqrt{2}$ on one input, by the triangle
inequality. Forwarding exact scale distinguishes these inputs.
For a general rounded $\hat z$ and exact saved moments, rebuilding
$x$ from $\hat z$ before exact projection incurs output error
$s\|W(\hat z-z)\|_2$. With inexact moments or execution, their
errors must be included in the same receiver budget.

If the late branch normalizes $F(x)$, its exact output and
moments recover $F(x)$. For linear $F(x)=Lx$ on a full-dimensional
domain, an exact reconstruction of $Wx$ from $Lx$ exists
exactly when $\ker L\subseteq\ker W$. Necessity follows by
varying $x$ along a small feasible segment parallel to any
vector in $\ker L$. Sufficiency follows because $W$ then factors
through $L$. For nonlinear $F$, the corresponding condition
is constancy of $Wx$ on every feasible observation fibre.
The archived SDXL second GroupNorm uses a main-branch
intermediate, so the same-source construction gives no release
there. A late value that already serves another consumer can
substitute for a shortcut only if it meets this receiver condition
and its access, moments, reconstruction, and lifetimes fit a
cheaper joint schedule. Count the normalized vector's live
storage if this use extends its lifetime.

## When a local inverse changes the device service budget

The [streamed inverse witness](METHODS.md#a-four-vector-winograd-inverse-with-two-update-banks)
can be compared with an ideal external inverse at the same
absolute output requirement. Consider a dense spatial F(2,3)
tile, one group of 128 output lanes, BF16 matrix operands and
$C=K=128$. Assume sixteen matrix issues, one per transformed
coordinate, and one 128-lane FP32 product vector returned per
issue after fixed startup. The comparison uses a shared
half-duplex boundary for LHS delivery and returns. Its
sustainable capacity is $\beta$ B/tick. The weight panels
are warm, and the same prepared 256 B LHS vector per issue
is charged in both placements. Input preparation must sustain
one such vector per tick. Its arrivals, transform costs and
staging are included as common prerequisites of the witness.

Let the external inverse receive each product vector in a
fixed exact format of $p$ bits per lane without projection
on the matrix side. The local inverse returns four final
512 B spatial vectors. For a sustained period of $T$ ticks
per tile the necessary byte budgets are
$$
\begin{aligned}
\beta T &\ge 4096+256p &&\text{for external inversion},\\
\beta T &\ge 6144 &&\text{for local inversion}.
\end{aligned}
$$
This prices an ideal external inverse with no cost for
unpacking or computing, as long as it uses that return
representation. Headers, metadata, spills and cold weight
delivery would be additional. The eight-bit exact format
is the wire-volume break-even point. Sizes based on FP32
alone cannot justify local inversion if external product
packing is already available at eight bits. An alternate
format that transmits sufficient combinations instead of
the individual products changes the interface and has its
own work and retention obligations.

At $\beta=384$ B/tick, with 128 B link time slots and
$T=16$, an explicit local schedule reserves two link slots
per tick for the next prepared LHS vector and one slot per
tick to emit a previous tile. Four ticks convey each spatial
vector. Use two tile-sized egress buffers, 4 KiB total,
so that a completed tile can be sent while its successor
is finished by the local inverse. Four FP32 accumulator
vectors take another 2 KiB. Reserve the input latch,
two update channels with the specified operand service,
product delivery at 512 B/tick on the local side, and the
egress capture from each ready output. The link allocations
are achievable only if the arbiter supports the stated
granularity without extra direction-change slots. The
witness is a steady-state schedule. Its pipeline latency
includes the completion of a tile before it begins its
scheduled boundary drain.

In this model the local route attains the 16-tick tile
period. An external FP32 return needs at least 32 ticks
on the same link. Any admitted $p>8$ exact word format
still prevents the external route from reaching 16 ticks.
The standard dense implicit im2col comparator needs
$4\lceil9C/K\rceil=36$ matrix issues per tile at this
shape, hence at least 36 ticks on the common one-issue
array even under ideal transfer and compute scheduling.
The comparison covers these lowerings and interface
choices. It does not exclude richer external encoders,
alternate matrix mappings, or a full-duplex boundary.

There is a finite equal-output witness for a restricted
operand family. For integer input and filter elements with
$|x|\le32$ and $|w|\le8$, use the usual F(2,3) input
transform with two signed entries per one-axis transform
row. The transformed activations have magnitude at most
$4\cdot32=128$. Double the one-axis filter transform,
whose largest absolute row sum is then three. The resulting
integer transformed filters are four times the ordinary
two-axis filters and have magnitude at most $9\cdot8=72$.
Both operands are exactly representable in BF16. Each
coordinate's FP32 sum over 128 products has magnitude
bounded by $128\cdot128\cdot72=1{,}179{,}648$, including
during accumulation. The inverse's sufficient range bound
is nine times that, $10{,}616{,}832<2^{24}$. The
[scaled-integer receiver proof](METHODS.md#a-four-vector-winograd-inverse-with-two-update-banks)
therefore covers both placements on these products.
Rescale the four spatial outputs by $1/4$ before the
common receiver. The real Winograd identity gives the
same integer-valued results as direct convolution. Its
direct FP32 accumulation is also exact in this family
since $9\cdot128\cdot32\cdot8<2^{24}$. A bitwise contract
that distinguishes signed zero is separate.

The candidate operating region follows from the specified link
and service budgets. The result favors moving the inverse when there is
sustained product traffic, no sufficiently cheap external
return format, room for the counted local service and
time for the final drain. Existing accelerator interfaces
may already support the placements or lack the link slots,
independent internal path or input preparation rate that make
the witness possible. Those conditions need verification
before proposing a hardware-only feature.

## Cold starts and the cost of changing weight contexts

The local-inverse schedule assumes that an issue can select
any of sixteen transformed weight panels without occupying
an extra matrix or link slot. A panel merely present in
argument memory may still require a separately charged
programming transaction. These cases impose different
constraints.

**Cold link with issue-ready contexts.** Let $T$ count the
tiles in one finite call. Keep the same C128, K128, N128
comparison, with weights supplied once per call. Each weight
panel is 32 KiB. Local Winograd has sixteen panels; direct
im2col has nine, reused across its four spatial positions.
The otherwise unchanged boundary demands are 6,144 B per
local tile and 11,264 B per direct tile. Thus the local route
has strictly smaller total compulsory link volume only when
$$
T>\frac{(16-9)\,32\,768}{11\,264-6\,144}=44.8.
$$
This volume crossover does not determine elapsed time.
For example, at 384 B/tick a sufficient test for the
local execution to beat any direct schedule in the same
menu is
$$
1366+16T+d<
\max\left\{36T,\left\lceil
\frac{9\cdot32\,768+11\,264T}{384}\right\rceil\right\}.
$$
The left side is a constructive upper bound if all weight
delivery can be completed in 1,366 ticks and $d$ bounds
remaining startup and drain beyond the 16-tick tile periods.
The right side grants the direct plan perfect overlap of
transfers and issues. It still charges the exact direct
compulsory volume. If $d=16$ in the declared schedule, the
strict inequality holds from $T=47$ onwards. At $T=46$
the link lower bound and local upper bound coincide. This
is a conditional guarantee; the 16-tick tail allowance is a
parameter example. If the weights cannot be made issue-ready
by the link transaction alone, load plus programming replaces
the weight-delivery term. Conversely an independently priced
weight channel or warm retained panels change both estimates.

**One programmable context with serial programming.** Suppose
each cohort consists of $g$ tiles, all needing the same
sixteen distinct panels. There is one active programmed
context, with no free switch among resident panels. For a
cohort that uses each panel in a single activation interval,
each interval must issue that panel for all its tiles. Just
before the interval that first makes a spatial output ready,
the earlier coordinates span four spatial receiver directions
per tile. Indeed, the first soon-ready output has eight of
its nine products already captured, and those eight contain
the independent two-by-two subset in the
[live-rank proof](METHODS.md#live-rank-when-a-linear-receiver-can-emit-early).
Assuming independent tiles, the joint prefix map is block
diagonal with rank $4gN$ and no output is yet ready. This
gives a linear-state lower bound, attained at the level of
state coordinates by separate tile streams with four
accumulators per tile. The independence premise holds,
for example, on an admitted model with non-overlapping
source patches and a diagonal channel mapping. Overlapping
patches or a finite format with a different coding budget
require a reachable-domain bound. The per-tile state
scheme gives a constructive space cost in FP32 independently
of the rank lower bound.

For an arena measured in slots of 512 B and reserved for
that four-vector FP32 scheme, $g\le\lfloor B/(4\cdot512)\rfloor$
for an arena of $B$ bytes, before staging and result queues.
For $H$ sequential cohorts with one active context, at least
$16+15(H-1)$ programming events are necessary starting cold.
Only one context can carry across a cohort boundary. A fixed
row-major order that does not share the last context of one
cohort with the first of the next charges sixteen per cohort
and preserves the earlier inverse schedule. If programming
occupies $\gamma$ ticks on the same serialized resource as
matrix issue, the matrix demand is at least
$$
16T+\gamma[16+15(H-1)] .
$$
The warm 16-tick period is impossible under this serial
contract with positive $\gamma$ and repeated finite cohorts.
An increased cohort size amortizes programming and increases
required live receiver state. This statement concerns plans
that program each context once per cohort. Interleavings
that jointly reuse extra contexts, spill partial state or
recompute have other costs and require a different bound.
The proof gives a design distinction: fast issue selection,
simultaneous receiver capacity and cold bytes cannot be
exchanged using a single number for cache residency.

The [finite convolution context archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/d43f10d96eece1bdd1a4baadf57f0fbb7b440ebc/reports/statistics/2026-12-16-conv-weight-contexts/README.md)
already separates prepared weight fills and live staging.
Its mixed routes sometimes fail even an optimistic lower
bound although some coefficients can be shared across modes.
It does not charge programming beyond a fill. The bounds
above explain why adding that missing service can change the
hardware choice even when the argument SRAM can hold every
prepared weight panel.

## When format disclosure changes a matrix-to-vector checkpoint

The
[exact requantization record](FORMAT.md#a-format-guarantee-can-replace-a-narrow-late-range)
is useful only if the writer knows enough about the late
receiver when it must release the original result. Mode
correlations alone need not reduce the record. Suppose that
early values in the lanes are independently reachable.
A control observation $h$ available at the write permits
a set of future mode assignments $\mathcal M(h)$. For lane
$i$ and assignment $m$, let $E_{i,m}$ be the set of adjacent
old values distinguished by a legal late contribution to
that lane. Use the same exact monotone receiver convention
as in the threshold result. Assume for any early history
the declared assignment and required distinguishing
continuations are legal, and that the receiver delivers the
lane outputs. Then the exact minimum number of retained
bits, before physical alignment and service, is
$$
\left\lceil\sum_i\log_2\left(
  1+\left|\bigcup_{m\in\mathcal M(h)}E_{i,m}\right|
\right)\right\rceil .
$$
For each lane take the interval classes determined by the
union of edges. If two early histories differ in any class,
there is an assignment and a late contribution that distinguishes
them at that lane. This same continuation is feasible for
both histories. Therefore one record for each tuple of lane
classes is necessary. Conversely encode that tuple and use
a representative in each class. All admitted assignments
then give their required outputs. This is a fixed-width worst
case. It permits arbitrary joint coding of the lanes after
the stated observation.

Consider two rows of 128 independent 16-bit nonnegative
matrix results. Their vector receivers use the exact
saturating floor code with step 256. Exactly one row
has late contributions in $\{0,256,\ldots,65280\}$ and
the other has contributions in $[0,65280]\cap\mathbb Z$.
The unknown assignment can place either row in the
broader mode. The receiver learns that assignment.
Without the assignment at the checkpoint, every lane
must allow all 65,281 classes of the broader mode, even
though that mode will occur for only one row. The total
abstract state is $\lceil256\log_2(65281)\rceil$ bits.
This exceeds three 128 B slots, since each factor
65,281 exceeds $2^{15}$. With a known assignment, one
row needs eight bits per lane and the other sixteen.
The joint abstract minimum also exceeds two slots, and
the aligned 384 B record of three slots suffices.
The information restriction distinguishes a guaranteed
count of wide rows from knowing which row is wide.

One concrete interface has an independent descriptor
field in a previously scheduled control transaction, a
128 B retained-record port with three available slots
and a producer that must release both original rows by
the end of those slots. The descriptor identifies the
broad row before the first transfer. In slot one, read
the 256 B narrow source row, extract its high bytes and
write a 128 B record. Use slots two and three for the
two halves of the wide row. The receiver later gets the
same assignment, reads those three slots and executes
the common numerical contract. The witness needs
256 B/tick of source-side read and extraction in slot
one, in addition to the narrower state port. The source
buffer for both original rows starts at 512 B, and the
384 B reservation is for a separate persistent bank.
The simultaneous reservation during the transfer can
therefore reach 896 B across the two banks. The witness
does not imply a total cut capacity of just 384 B. Any
read service after retention is separately reserved as
three payload slots plus the descriptor access.

A fixed wide representation needs four payload slots.
If the format assignment misses the release deadline
and no other copy survives, the arbitrary-coding bound
also excludes any three-slot write. Delaying the overwrite
can change that conclusion only by charging the still
live state or a permitted reread. If the assignment
requires a new separately rounded 128 B transaction on
the same link, the proposed three payload slots and that
transaction need four slots. An existing command bit can
avoid that extra link slot, subject to control delivery
and retention. If both rows may be broad, a four-slot
fallback or an extended deadline is needed for that
contract. An expected count of exceptional rows cannot
substitute for a guaranteed bound.

This yields one testable interface provision: make format
admission visible before a constrained result write when
the allowed checkpoint widths actually cross a physical
capacity or service boundary. A compiler that knows the
assignment, or an existing writer that already uses it in
time, can achieve the same layout without hardware changes.
If the guaranteed format is only computed after the write,
the useful change is earlier visibility or a different
release policy. Additional port traffic, late disclosure
and addressability of packed fields decide which change
can support the exact receiver.

## Minimum early descriptor for a family of width assignments

Let an exact receiver have two nested per-row equivalences:
a narrow mode with $K_n$ distinguishable row values, and
a wide one with $K_w>K_n$. Every narrow distinction is
also a wide distinction. The row inputs vary independently.
A mode assignment is a subset $A$ of the $n$ rows that
will use the wide receiver. The family of possible subsets
is $\mathcal A$. An early controller can observe $A$ but
may send only a fixed-size descriptor whose value depends
on $A$, independently of the earlier row values. The
decoder eventually sees the actual mode assignment. No
hidden side channel supplies assignments to the writer.

If descriptor value $h$ allows a cell of assignments
$\mathcal A_h$, the necessary and sufficient abstract
record size in bits is
$$
\left\lceil n\log_2 K_n+
 \left|\bigcup_{A\in\mathcal A_h}A\right|
 \log_2(K_w/K_n)\right\rceil .
$$
This uses the
[joint mode-label bound](#when-format-disclosure-changes-a-matrix-to-vector-checkpoint).
Every row in the union must be represented by its wide
classes. Encoding the selected classes separately, or
jointly if packing at fractional bit counts is useful,
is sufficient. The full eventual assignment is not needed
at the writer. It suffices to tell the writer a superset
within which the wide rows are guaranteed to lie.

Suppose the physical target can hold any layout with
up to $r$ potential wide rows and cannot hold a layout
that has more than $r$ candidates, even with arbitrary
coding in this checkpoint model. This assumption can be
checked from the abstract lower bound and a concrete
packing. If the payload is a common $B$-bit word with
no further alignment restrictions, the abstract value of
$r$ is the largest integer satisfying
$n\log_2 K_n+r\log_2(K_w/K_n)\le B$.
With explicit slot reservations, compare the lower bound
for $r+1$ to the constructed allocation for $r$.

The minimum descriptor alphabet is the minimum number of
$r$-element supersets whose contained assignments cover
$\mathcal A$. Indeed, each descriptor cell needs its
union to fit, so it admits a containing $r$-set.
Conversely send the index of any covering set containing
the actual assignment and use that set's preset layout.
If all $k$-subsets can occur for $1\le k\le r\le n$, this
is the covering-design number $C(n,r,k)$, with lower bound
$$
C(n,r,k)\ge
\left\lceil\frac{\binom nk}{\binom rk}\right\rceil .
$$
The controller needs $\lceil\log_2 C(n,r,k)\rceil$ bits.
For $k=1$ the optimum is $\lceil n/r\rceil$ descriptors;
for $r=k$ each possible assignment needs its own
descriptor. At $r=n$ no early descriptor is needed.
A smaller supported assignment family can reduce the
label requirement, provided its restriction is justified
before using the design.

Pairwise compatibility does not characterize the valid
cells. With three rows, one wide row at a time and space
for two wide candidates, every pair of modes can share
a descriptor. The three modes together cannot. Thus a
test that records only pairwise conflicts would allow one
label although two are necessary.

**A seven-row service comparison.** Use seven of the
128-lane rows from the preceding example, two genuinely
wide rows per group, and ten 128 B payload slots.
Three candidate rows can use two slots each and the
remaining four use one. Four candidates would require
more than ten slots even before alignment: each narrow
row has $2^{1024}$ classes, and each broad row has
$65{,}281^{128}>2^{1920}$ classes. Thus $r=3$.
Each triple covers at most three of the 21 possible wide
pairs. The seven cyclic translates of $\{0,1,3\}$ modulo
seven attain the counting bound. Its pair differences
up to sign are one, two and three, so translating this
triple covers every unordered pair exactly once. Send
the triple index in three early bits. The writer reserves
ten payload slots. An exact label of the actual wide
pair needs five bits and permits nine slots. The static
layout with no descriptor needs fourteen slots.

The construction therefore gives an explicit trade
between early information and physical capacity, with
no need to guess which data will arrive. It does not
grant a free source for the three-bit descriptor. If
the controller lacks the mode assignment at issue time,
only available observations can select the covering set.
Routing, lookup time, source-side writes and the storage
of layout metadata must fit the reserve. A compiler
can realize the same code if it receives the applicable
mode facts before the deadline. The combinatorial
cover concerns the description of those facts; it does
not by itself make them observable.

### Obtaining the descriptor from distributed format flags

The covering number assumes that the descriptor producer
already knows the width assignment. Consider instead one
immutable format bit at each of $n$ banks. Exactly $k$ of
them are wide, and all such assignments are legal. The
controller can read one addressed bit per probe. It must
output a set of at most $r$ candidates containing all wide
rows. First allow any set as the output descriptor.
For $1\le k\le r<n$, the exact worst-case number of
probes, even with adaptive addresses, is
$$
q_* = n-r+k-1 .
$$
After observing $k$ wide flags the complete mask is known.
Before then, every unread position can be wide. Hence the
candidate set is all rows except those observed narrow.
It fits exactly when at least $n-r$ narrow flags are
known. Both stopping criteria are independent of query
order, and at most $k-1$ wide and $n-r-1$ narrow flags can
be seen without satisfying one. Conversely an adversary
can give those two unresolved counts within $q_*-1$ reads.
There remains one wide flag among $r-k+2$ unread rows, so
the controller cannot exclude any of them. A fixed set of
$q_*$ reads also suffices when every containing set of
size $r$ can be sent. For $r=n$ no flags have to be read.

The minimum descriptor alphabet from full information
and the minimum probe count need not be jointly attainable.
For the seven-row, two-wide, three-candidate example,
$q_*=5$ and the minimum full-information alphabet has seven
triples. Any seven covering triples cover each pair exactly
once. Suppose an adaptive policy promises five probes using
those seven triples. Along a transcript of four narrow
flags, let $T$ be the three unread rows. A fifth probe
reporting wide leaves all of $T$ possible, so $T$ must be a
descriptor triple. Now follow the same first three
narrow flags but change the fourth to wide. That fourth
row $a$ lies outside $T$. If the fifth read reports narrow,
both still-unread positions in $T$ could be the second
wide row. The necessary triple comprises $a$ and those two
positions. It cannot coexist with $T$ in a seven-triple
cover because the pair from $T$ would be covered twice.
Both adversarial continuations satisfy the two-wide
promise. Six observations do suffice with seven triples:
reading six flags determines the last flag from the count.

A three-bit field can actually represent eight descriptor
values. One extra value restores the five-probe optimum
with adaptive reads. Number the rows $0$ through $6$.
Use the following triples, including a named triple $B_j$
for each possible earliest positive at zero-based index
$j\le4$:

| Layout | Three possible wide rows |
|---|---|
| $B_0$ | $0,1,6$ |
| $B_1$ | $1,2,4$ |
| $B_2$ | $2,3,6$ |
| $B_3$ | $3,4,5$ |
| $B_4$ | $4,5,6$ |
| Additional | $1,3,5$ |
| Additional | $0,2,5$ |
| Additional | $0,3,4$ |

These cover all 21 pairs. Probe in ascending order until
the first wide row $j$ is found. If this happens by row
four, defer the other two members of $B_j$ and probe
every remaining row outside $B_j$. Including the probes
before the first wide flag, this uses at most five probes.
If a second wide row is seen, use any triple covering
the known pair. Otherwise use $B_j$. If the first five
flags are narrow, rows five and six are wide and $B_4$
contains both.

By contrast a fixed set of five flag reads requires at
least nine triples and hence four descriptor bits.
For a result with only one observed wide row, the
controller must use the triple containing that row and
the two unread rows. This forces five triples. None of
these contains a pair of observed rows, so the ten
such pairs require at least four more triples. Four
suffice: label the observed rows $0$ through $4$ and
use $\{0,1,2\},\{0,3,4\},\{1,3,4\},\{2,3,4\}$.
The mandatory triples already cover all pairs with at
least one unread row.

This separates a three-bit descriptor delivered by a
controller with the complete mask, a five-read adaptive
controller using eight layouts, and a five-read fixed
budget using nine layouts. All write the same ten
payload slots with the same exact receiver. The
adaptive choice has a response dependency between
probes. Five parallel reads can fit a deadline that
five dependent reads cannot. Any claim of advantage
must price which flags exist, the read windows, lookup
time and how the resulting descriptor reaches the writer.
A locally supplied aggregate fact, such as a guaranteed
containing set generated with the format, can bypass the
specified one-bit observation model. The probe lower
bound does not rule out such an interface.

## Gemmini control for narrowing ahead of a late integer join

The [pinned Gemmini ISA and memory description](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#memory-addressing-scheme)
gives the compiler a full-width or narrow accumulator
read. The accumulator address selects whether writes
overwrite or accumulate. For a read, it selects whether
to bypass the scaler and activation. Narrow output is a
conversion on the read path; it does not shrink the
still-live wide accumulator row. The [default scaling
implementation](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/Configs.scala#L111-L143)
uses FP32 scaling and nearest-even integer conversion.
The [result path](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/AccumulatorScale.scala#L72-L86)
clips to the narrow type. Use activation disabled and signed 8-bit saturation in
the following comparison. The examples use small integers
and a power-of-two scale, so conversion to FP32 and
multiplication are exact. No device timing is inferred.

Let the reference first add a late contribution $z=sm$
to the wide integer $x$, then divide by $s$ and round
to nearest even, followed by signed byte saturation.
Here $s$ is a power of two and $m$ is a signed integer.
A compiler can use the wide route and schedule the
narrow conversion after the addition. This control can
retain the accumulator if it is still live, or pay for
full-width storage and retrieval if the row must leave
it. If all early rounded codes fit the signed byte and
either no halfway value is reachable or all $m$ are even,
the existing narrow read followed by integer $m$ addition
and final clipping is also exact. Away from a tie,
translation by an integer commutes with rounding. At a
tie, translation by an even integer preserves the parity
choice. This certified subset needs only a mapping change
if the remaining addition and saturation already have
adequate vector service.

Two effects invalidate that shortcut on a wider domain.

- For $s=2$, $x=0$ and $x=1$ both convert to byte zero
  before the join, while the same $z=2$ gives final codes
  one and two. No decoder using just that narrow byte
  and the revealed $z$ can repair the collision.
- For $s=2$, $x=254$ and $x=300$ both convert to byte
  127 before the join. The same $z=-60$ gives final
  codes 97 and 120. There is no tie here. Early
  saturation alone erased the information.

### A specialized ties-to-even record

An exact alternative can retain only the rounding-relevant
state. Write $x=sk+r$ with $0\le r<s$ and $s$ even.
Define an integer label
$$
e(x)=2k+
\begin{cases}
0,&2r<s,\\
1,&2r=s,\\
2,&2r>s.
\end{cases}
$$
After the late integer increment $m$ is known, set
$u=\lfloor e/2\rfloor+m$. If $e$ is even the result
before saturation is $u$. If $e$ is odd, the result
is $u+(u\bmod2)$. This uses the parity of the *final*
integer part to resolve a halfway value. All computation
is in the exact integer lattice before the final
receiver saturation.

On a domain with $N$ complete consecutive bins and
$s\ge4$, the label set has $2N+1$ elements. The labels
0, 1, 2 of the first bin are followed by increments of
two from bin to bin, because the upper class of one
bin matches the lower class of the next. If $m=0$ and
$m=1$ are legal and neither causes saturation anywhere
on this domain, all these labels are necessary. As $x$
increases across either midpoint transition, one of
the two parity choices distinguishes the adjacent
labels. Monotonicity then distinguishes all nonadjacent
labels as well. This gives a sharp fixed-width bound
for this receiver, with early saturation excluded from
the record itself.

For example, take $s=256$ and $0\le x<64s$. There are
129 labels. A signed byte can store $e-64$ in
$[-64,64]$ and both parity choices fit comfortably in
the final signed output. The required label is a midpoint
classification with a widened meaning, rather than the
ready-to-use byte produced by the default narrow read.
It also satisfies $e(x+sm)=e(x)+2m$ under the same
integer alignment, so an exact sequence of such updates
can keep the label while its integer range remains legal.
The compiler can synthesize it by accessing the original
accumulator integers and using integer vector operations,
if their service is available. That route must charge the
wide access, the label operations and the lifetime until
the write. Putting a dedicated conversion on the result
path is a distinct hardware proposal. Its possible value
is to deliver this label before a constrained boundary
without a separate wide round trip. The documented ISA
alone gives no guarantee that this changes a deadline,
nor a reason to require hardware if the compiler can
already schedule the classified record within budget.

## The receiver must be known before the information it needs is selected

The [common clamp-or-floor result](COMPOSITION.md#a-common-record-before-the-late-receiver-is-selected)
gives a case in which independently optimized numerical
and control choices cannot be composed. It yields a
physical checkpoint decision if the two implementations
are compared at the same interface, rather than at their
respective best control assumptions.

Consider the proved integer receiver pair, with at most
four early operand bits per lane and independent inputs
in 128 lanes. The early message is produced per lane.
The vector receiver uses a common operation selector for
all lanes. Allow arbitrary joint encoding of the first
bank's lane records after their messages are observed,
and grant the strongest legal decoder. Fix the deadline
at which both uncompressed operands must be released.
There is no other reader, replay or shadow copy in the
comparison. Fused writes and codecs are allowed if they
maintain that contract.

With the receiver known before the early messages, use
the optimal range message for clamp and residue message
for floor. The first bank needs at most 14 bits per
lane in either case, and the second needs 12. Packing
those fields in 128 lanes takes 224 B and 192 B. At a
32 B transfer granularity, this is seven writes and six
writes. The group selector can be one separately visible
control bit. It must arrive early enough to select the
message generator as well as the checkpoint codec.
The witness assumes the codecs can fill the writes and
that generation and transmission of the per-lane operand
messages are reserved at both placements. Input buffers,
metadata layout and decoder readout need separate
reservations. The numeric result supplies the payload
witness and does not price an implementation of those
codecs.

If both programs are still possible at the write, the
same arithmetic and message budget cannot fit the
224 B first-bank record. In each lane choose a largest
message bucket. These choices can be realized together
by independence. For each such bucket there are more
than $2^{15}$ distinguishable histories at the first
bank. Any two vectors of class labels that differ in
one lane can be separated by a common continuation
choosing the operation and value that witnesses the
difference in that lane. This remains true when the
operation is common to all lanes. Thus even a joint
first-bank code needs over $128\cdot15$ bits, or
over 240 B. The second bank independently needs at
least 192 B in the same fixed-message comparison.
On a shared record port the total is consequently
over 432 B, at least fourteen 32 B writes. The
mode-visible codec needs thirteen. The lower bound
is conditional on the separate four-bit-per-lane
early messages. A richer joint observation path can
change it and is a distinct implementation.

### Disclosing the receiver after the message can also be too late

Suppose the first-bank writer learns the receiver before
writing but the four-bit message function was already
fixed without it. It may now use different codecs for
the two receivers. In a largest bucket, let $p\ge4096$
be its population and $r$ its count of residues modulo
256. A first-bank 14-bit record for the floor receiver
requires $512r+1-\boldsymbol{1}\{0\in R\}\le2^{14}$,
where $R$ is the bucket's residue set. In particular
$r\le32$. But the ordinary clamp edge count in this
same bucket is at least $(256/r)p$. To see this,
partition the shifted clamp intervals by connected
components. In each one, the count of start values
is at most $r$ per period, and the 4,096-edge
intervals extend the union beyond the span of their
starts. The
[component estimate](COMPOSITION.md#a-common-record-before-the-late-receiver-is-selected)
then gives the displayed bound. With $r\le32$ and
$p\ge4096$ it is at least 32,768 edges, before
adding the initial class. Thus the clamp cannot fit
the same 14-bit record. This proves that late codec
selection alone cannot match the two early-known
controls. On a group with per-lane messages choose
the same largest-bucket test in every lane. Some
lanes could prefer clamp and others floor; each lane
nevertheless has a sum of the two log-profile counts
strictly above 28 bits. Indeed the clamp has at
least $(256/r)p+1$ profiles, and floor has at least
$512r$. Their product exceeds
$256\cdot4096\cdot512=2^{29}$. At least one of the
two common receiver modes therefore requires over
14.5 bits per lane on average in the first-bank
record. The second bank still needs 192 B for that mode
on the same bucket choices. The two records together
exceed thirteen 32 B writes even when joint coding is allowed.

This is a candidate criterion for a result-buffer or
ISA feature: make the receiver selection visible at
the earliest event whose numerical partition depends
on it. The comparison isolates this event between
message generation and the record write and is
falsifiable. If software can choose the message from
existing graph configuration before that event, the
same exact witness works with the existing visibility
mechanism. If the supposedly late interface can still
achieve thirteen writes without changing the observation,
source lifetime, joint message rules or final acceptance,
then some condition of the exclusion is wrong. The
inference for a real design requires the code and
control to fit the calendar and must charge the cost
of advancing the selection. Earlier visibility is
not an architectural improvement when its cost
consumes the saved slot.

## NVDLA fusion as a static control

The [NVDLA v1 convolution and SDP path](../../literature/papers/2026-nvidia-nvdla-winograd.md#convolution-to-sdp-control-refreshed-2026-12-21)
tests whether the early receiver selection model fits an
existing accelerator. In the documented online elementwise
mode, SDP takes one operand directly from convolution
and a second operand from memory. Software can configure
the receiving operation before enabling its register group.
A group remains fixed while enabled. The ordinary compiled
convolution-to-SDP join therefore offers an explicit static
control with no compulsory intermediate memory checkpoint
between those stages. A slow second operand can still
delay the operation. Internal delivery SRAM and credit
service remain in the path.

This control excludes the premise of an unresolved
receiver selection for the fused static layer. It does
not remove the prior CACC conversion. For integer
convolution the CACC sums can be wider than 32 bits,
and the delivery path stores already rounded and
saturated 32-bit results. The
[precision specification](https://nvdla.org/hw/v1/ias/precision.html)
defines shift rounding with ties away from zero. Even
a late contribution aligned to the shift scale does
not in general license moving that rounding across the
join. For example, take a quantum of four, earlier
values two and three, and a common later contribution
of minus four in the original integer unit. Rounding
the earlier values after division by four gives code one
on both. A late decoder with just that code cannot
distinguish them. Rounding the exact sums divided by
four instead gives minus one and zero. These small
values avoid saturation. This is a counterexample to
arithmetic equivalence with a *different* reference,
the wide addition followed by rounding; it is not an
error in the specified NVDLA computation.

If both pre- and post-add scaled values stay in range,
the shift quantum is $s$, and the late contribution
is $sm$ for integer $m$, early rounding followed by
integer addition differs from late rounding only on
halfway inputs crossing the origin under this rounding
rule. Non-halfway inputs translate without changing
their fractional part relative to a boundary. A
halfway input can switch tie direction when its sign
changes. The difference in that case is one code unit
before common saturation. Thus a local exact contract
can use early rounding when it excludes such ties or
sign crossings. If it admits this difference, propagation
to the final receiver still needs a bound.

The [midpoint label](#a-specialized-ties-to-even-record)
also supports the half-away mode on the exact integer
domain. Given an odd label and lower integer part $u$
after the late increment, choose $u+1$ when $u\ge0$
and $u$ otherwise. This replaces the parity check used
for ties to even. For an even label the late increment
alone still suffices before clipping. A future selection
between these two rounding modes can share the same
label. A single already-rounded code can fail for
either mode under its respective unresolved late
obligations.

The documentation control therefore rejects adding
dynamic receiver metadata for this ordinary fused static
path. It does leave a well-defined separate proposal:
choose a representation at or before the documented
CACC conversion when a real downstream acceptance
contract cannot be met by the existing programmed
truncation and the compiler cannot retain precision
through another legal mapping. Evaluating that proposal
requires the actual accumulator support, downstream
eligibility, delivery-buffer costs and a matching
static control. This rejection does not supply an
independent cycle estimate for the new path.

## What a GRN output reveals about the original activation

In [ConvNeXt V2 GRN](../../literature/papers/2023-woo-convnext-v2.md),
let $x_j$ be the spatial vector of channel $j$. For $C$
channels define $r_j=\|x_j\|_2$,
$t=\epsilon+C^{-1}\sum_j r_j$ with $\epsilon>0$,
and $a_j=1+\gamma_j r_j/t$. In exact arithmetic the
output obeys
$$
y_j-\beta_j\mathbf 1=a_j x_j.
$$
This has a different invariance from mean subtraction.
If the late branch supplies $a_j$ and $y_j$ for the
same source, nonzero $a_j$ suffices to recover the
original channel. If $a_j=0$, a record-free replacement
is valid only for receivers that do not distinguish
the remaining histories of that channel. For example
with one channel, $x=\pm\epsilon$ and $\gamma=-2$,
both histories have $r/t=1/2$ and the same zero gain.
The output is $\beta$ in both, even if the norm is
also revealed. An original-sign receiver cannot be
reconstructed. Learned signed gains therefore require
a verified range, even before considering rounding.

For nonnegative $\gamma_j$ there is a stronger exact-real
fact: the whole output and known parameters determine
$x$ without separately transmitting the norms. Let
$s_j=\|y_j-\beta_j\mathbf1\|_2$ and $d_j=r_j/t$.
Then for fixed proposed $t$ solve
$$
d_j+\gamma_j d_j^2=s_j/t
$$
for the unique nonnegative $d_j(t)$. The function
$d_j(t)$ is continuous and nonincreasing in $t$.
The consistency condition
$$
C^{-1}\sum_j d_j(t)=1-\epsilon/t
$$
has exactly one solution for $t\ge\epsilon$.
At $t=\epsilon$ the left side is nonnegative and
the right side is zero. At
$t=\epsilon+C^{-1}\sum_j s_j$, use
$d_j(t)\le s_j/t$ to bound the left side by the
right. The right side strictly increases, giving
uniqueness, also when the interval is a single
point. Then recover
$x_j=(y_j-\beta_j\mathbf1)/(1+\gamma_j d_j(t))$. This demonstrates a structural
case where loss of the moment record does not imply
information loss. It requires reductions over the
output and a scalar solve. It supplies no lightweight
reconstruction schedule by itself.

Even nonnegative gains do not give bitwise
recoverability. In a one-coordinate channel let
$\gamma=0$, $\beta=1$ and $x=\pm2^{-26}$. These
are normal FP32 values with equal norms. Both
$1+x$ round to one in FP32 nearest-even. The stored
output and the norm therefore do not distinguish
the original sign. For a finite target allow an
approximate reconstruction only if it meets the
downstream numerical obligation. For example,
when exact nonzero gains and biases are available,
a rounded $\widehat y$ changes a fixed linear
receiver $W x$ by
$W D_a^{-1}(\widehat y-y)$ in exact reconstruction
arithmetic. Here $D_a$ applies each channel gain to
its spatial entries. A small gain can amplify the
error. Other arithmetic, gain error and bias error
need separate terms in the bound.

The [preselected paired GRN archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/3762fbbaf78f1d0dcb6b44a7b34d1972977cc862/reports/statistics/2026-12-05-grn-paired-inference/README.md)
documents the forward GRN-to-fc2 contract, where
the matrix consumes the modulated activation. It
compares putting the affine gain on activations
or on weights, with requantization and current
source statistics charged in its arithmetic.
It provides no second exact reader of the raw
source at the tested boundary and does not
exercise reconstruction of that source. In
particular, global invertibility of a restricted
GRN does not reduce required state for this
documented sole receiver: it already consumes
the forward output. The archive verifies the
specified paired computations but does not
certify nonnegative gains, inverse accuracy,
a cheaper late shared representation or port
timing. To justify removing a raw retention
obligation by reconstruction, a new control must
first exhibit that obligation and demonstrate
the same-source, gain, rounding and lifetime
conditions at its actual deadline.

## Replaying the SDXL shortcut source from before resize

The [literal SDXL shape trace](https://github.com/Vokerlee/tensor-inference-experiments/blob/86d3e9738bfc31257944299401db8767662bc5d9/reports/statistics/2026-12-01-decoder-source-consumers/README.md)
identifies a specific replay alternative to the
[late shortcut fetch](#independent-transfer-check-at-an-sdxl-residual-barrier).
The source of the K512/N256 shortcut at event 110 is
the output of event 102, a dense 3×3 convolution after
nearest-neighbor upsampling at event 101. Events 132
and 131 play the same roles for the K256/N128 shortcut
at event 140. The shortcut reads the original
convolution output, independently of the main path
through GroupNorm and SiLU. Replaying a main-path
normalized activation cannot fulfill that raw read.

The alternative keeps the pre-resize BF16 source
accessible and regenerates the high-resolution raw
tile only for the late shortcut. For exact output it
must use the same padding, BF16 inputs and weights,
matrix reduction order, bias and output rounding as
the original producer. Its high-resolution BF16
output then feeds the unchanged ordered 1×1 projection,
and the unchanged main branch meets the same residual
addition. This is a sufficient deterministic arithmetic
contract, not an observed numerical comparison.
One cannot replace the two convolutions by a fused
weight product and drop the intermediate BF16 rounding
under this contract.

Consider an aligned interior 32×32 tile. Including
the 3×3 neighborhood, the high-resolution read range
in each axis is from $2a-1$ through $2a+32$ for some
low-resolution coordinate $a$. Nearest-neighbor
upsampling maps it to 18 consecutive low-resolution
coordinates. With $C$ channels, the late raw fetch
is $2C\cdot32^2$ bytes and replay needs at least the
$2C\cdot18^2$-byte low-resolution patch if it is
fetched as a whole. In the ideal patch transfer
model this saves $1{,}400C$ activation bytes.
The new producer work uses
$32^2\lceil9C/128\rceil\lceil C/128\rceil$ matrix
issue rows on the archived BF16 engine. The common
projection and its output traffic are unchanged.

| Channels in raw source | Matrix issues added per tile | Activation bytes saved per tile | Saved DMA service at 32 B/tick, before weights or seed writes |
|---:|---:|---:|---:|
| 512 | 147,456 | 716,800 | 22,400 |
| 256 | 36,864 | 358,400 | 11,200 |

Replay thus cannot beat the raw fetch in a serialized
slot comparison, even with no charge for replaying
the weights. Overlap might change the conclusion.
The archived one-working-tile model does not measure
the idle matrix window in a modified replay calendar,
so these unequal service demands alone do not rule
out a faster joint schedule.

**A capacity limit on amortizing cold replay weights.**
Consider a cold cohort of $g$ whole tiles, with no
persistent replay weights or new weight compression.
Assume each producer panel is fetched once per cohort
and served across all $g$ tiles before the next panel.
Even granting ideal contiguous seed reads and no
replay spills, DMA volume can strictly improve only
if $g(1{,}400C)>W$, where $W$ is the replay filter
traffic for the cohort. There are 144 or 36 panels,
respectively, of 32,768 B. This needs at least seven
whole tiles at C512 or four at C256. With the
existing whole-tile partial-sum organization, the
first panel of an N128 group creates
$32^2\cdot128\cdot4=512$ KiB of live FP32 state per
tile. All $g$ partials coexist before the next K
panel. The 2 MiB result arena gives $g\le4$, even
before scratch, so no such cold C512 replay reduces
DMA traffic. At C256 the possible saving requires
the entire result arena for those partials during
the common retention interval.

If a fresh low-resolution seed write is necessary,
its ideal map-wide cost per high-resolution interior
tile is $2C\cdot16^2$ bytes, counting each seed
element only once. The threshold then requires at
least eleven or six whole tiles, excluding both
cases in the same organization. If the seed instead
stays resident across the barrier, its entire map
occupies 64 MiB or 128 MiB at the two cuts. The first
uses the full global quota by itself, and the second
cannot use that route with a 64 MiB quota. This
comparison preserves the archive's initially
produced high-resolution backing source used by the
common main-path schedule. Fusing away that backing
write is a different schedule and must service the
normalization readers.

This analysis identifies when advancing the checkpoint
to an earlier graph cut trades backing reads for
matrix service and live partial sums. The exclusion
holds for cold replay with whole-tile, weight-first
reuse, not for finer row cohorts, independently
warm weights, shared halo fetches, or another valid
replay mapping. Exact arithmetic alone does not rank
these cases. The
[shared DMA calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/2f04807617ca5721495e244d7b298cd7826d58d9/reports/statistics/2026-12-20-sdxl-shared-bridge-window/README.md)
also shows why a new route would still require an
arrival and completion certificate on both shared
resources before claiming a latency advantage.

### A replay traffic bound independent of row grouping

For the same exact replay, one work item is an N128
output block for one spatial row, reduced through $K$
distinct weight panels. It visits each panel once in the
specified arithmetic order. Let $m$ be the number of
work items and $R$ the maximum number of simultaneously
live partials. Count all locations that can preserve
such a partial without crossing the priced DMA boundary,
including accumulated values in matrix registers. Suppose
at most $c$ of an item's necessary panels are already
available on the local side when that item becomes
live. Include programmed, prefetched and pinned weights
if they can be used without another charged transfer.
Panel sizes are $w$ bytes for this bound. A fetched
panel may serve many live work items.

With no spills, at least
$$
F \ge \left\lceil\frac{m(K-c)_+}{R}\right\rceil
$$
fresh panel fetches are required, independently of
row grouping, interleaving or prefetch order. For each
item, charge the first local availability of every panel
that was absent at its birth to its transfer while the
item is live. Each charged fetch can serve at most $R$
items this way. An item started after that transfer
can use the retained panel, but counts it among its
already available panels instead. This accounts for
early prefetch and reuse across item lifetimes without
assuming aligned cohorts.

If there are $s$ spills followed by reload of a complete
partial, with $a$ bytes per partial and all spill traffic
on the same boundary, split each work item into
resident episodes. Each episode may start with up to
$c$ panels already available. Counting once again gives
$RF+cs\ge m(K-c)$ and the combined traffic bound
$$
wF+2as\ge \frac{w}{R}m(K-c)
                 +\left(2a-\frac{wc}{R}\right)s.
$$
This variant allows interrupted service but does not
grant a cheaper encoding of the spilled partial.
If $2a>wc/R$, spilling raises the lower bound on
combined traffic even when it could improve timing.

For the SDXL C512 replay there are 262,144 spatial rows
and four N128 blocks per row, thus $m=1{,}048{,}576$.
Each item needs $K=36$ panels. A 2 MiB result arena
with a 512 B FP32 partial gives the optimistic
$R=4{,}096$, granting the whole arena to these partials.
At $w=32{,}768$ B and $c=4$, the weight traffic lower
bound alone is 256 MiB, equal to the full raw reread.
The bound still excludes a strict DMA saving even
if the compact seed costs nothing to fetch. Using
fewer than four resident panels only raises the weight
bound, and complete-partial spills raise the combined
bound because $2a=1{,}024$ B and $wc/R\le32$ B under
this cap. A candidate in this replay class needs more
than four locally available panels at some item births,
a larger effective live-partial budget, or a change
of numerical representation or contraction.

This does not show that the device has at most four
such panels. The argument arena may support more,
subject to the simultaneously resident LHS, weight
delivery and control requirements. The result is a
condition against which a proposed cache and schedule
can be checked. At C256 with $K=18$, the corresponding
weight-only bound at $c=4$ is 224 MiB, below the
512 MiB raw reread, so this bound does not exclude
that case. No native timing or unmodeled operand
format is inferred.

### How much would an exact partial code have to save?

In the C512 case of the
[row-independent replay bound](#a-replay-traffic-bound-independent-of-row-grouping),
keep $K=36$, $c\le4$, the 2 MiB result arena and the
unmodified dense panel schedule. Suppose one fixed-size
slot contains one N128 partial, now using $a$ packed
bytes. Even granting the whole arena and no spill,
$R=\lfloor2\,\mathrm{MiB}/a\rfloor$. With the
32×32 tiled patch reads, charge a full 18×18 seed
patch even at the boundary. Activation traffic then
decreases by 175 MiB per full map. A strict improvement
needs fewer than $175\,\mathrm{MiB}/32{,}768=5{,}600$
weight fetches. The panel bound thus requires at
least 5,993 concurrent partial slots, or $a\le349$ B.
Uniform integer bit widths per lane must be at most
21 bits even with perfect packing and no metadata.
If boundary patches are clipped at both ends of each
axis, the low-resolution fetch covers $286^2$ pixel
instances rather than $288^2$. The new activation
saving is 184,676,352 B. Strict improvement permits
at most 5,635 panel fetches, requiring at least 5,955
slots and $a\le352$ B, or 22 bits per lane. These
are necessary widths; the true crossover can be
stricter once the service and other storage are
charged.

The [24-bit-magnitude continuation witness](COMPOSITION.md#a-rounded-receiver-can-require-more-bits-than-its-output)
requires a 400 B fixed slot even though the result
is BF16. An architecture promising one such slot
format for the whole witnessed operand class cannot
guarantee either width merely from the result
type. In fact, if all 64 MiB of the low-resolution
seed must be fetched at least once, even perfect
spatial reuse leaves at most 192 MiB of activation
savings. A 400 B fixed slot gives a weight traffic
lower bound of 200 MiB before rounding to complete
fetches, since
$32{,}768\,m(36-4)\,400/(2\,\mathrm{MiB})=200\,\mathrm{MiB}$.
Thus the wider universal slot fails even that
optimistic traffic test under the same cap. This
comparison keeps the dense schedule and fixed slots
as design constraints. It does not impose that slot
size on a weight-specific SDXL format, exclude
joint coding of spatial rows, or apply the sparse
witness's actual weight traffic to SDXL.

### A conditional narrow slot in the replay budget

The [operand-bound certificate](COMPOSITION.md#certifying-a-narrow-partial-from-operand-bounds)
gives 336 B of exact payload for an N128 prefix on
its restricted domain. A 16 B header makes a 352 B
slot, aligned to 32 B. That meets the necessary
width for the boundary-clipped patch traffic case
above. It does not meet the 349 B screen when each
padded patch is transferred in full. Storage alignment
and activation fetch geometry affect the answer
even though neither changes the numeric guarantee.

The remaining capacity margin is small. A live set
of $r$ items, including $u$ FP32 fallbacks, costs
$352r+160u$ bytes. At the 5,955 live slots required
by the boundary-clipped screen, a 2 MiB arena
leaves room for only six wide items and no further
full slot, even before scratch or the port schedule.
This is an inventory constraint on any schedule
that reaches that live count, not a bound on how
often the fallback occurs. A predictor with high
mean admission coverage still cannot justify that
reservation on a workload with highly correlated
range failures. An early certified admission decision
can instead choose a different route before producing
live state.

The prefix tables need two signed sums per lane and
group. Even with one shared input range, evaluating
a lane-specific offset may need two integer products
and an addition per lane at each cut unless cached
or incorporated into the output path. Packing,
restoration and the needed state reads are additional.
A design can use this certificate as input to the
joint timing and capacity test. The width alone does
not establish a traffic-saving replay schedule or
admission on native SDXL weights.

## Obtaining a residue without exporting a wide accumulator

The
[Gemmini accumulator comparison](#gemmini-control-for-narrowing-ahead-of-a-late-integer-join)
gives an existing full-width bypass and a narrowed
path with nearest-even conversion and clipping
when the activation is disabled. Neither the
input datatype nor the advertised output width
certifies that the narrow path supplies an exact
low residue. The
[residue-fiber test](COMPOSITION.md#exact-residue-cost-after-a-monotone-narrow-read)
can prove that property from an actual wide
lattice and the configured scaling and saturation.
The division-by-four counterexample uses small
integers with exact FP32 conversion and scaling.

On the example 32 B interface, the 128-lane INT4
common hint has 513 bits; adding the worst-case
298-bit supplement makes at least 811 bits.
Even when the two records are ideally packed
together, this needs four transactions, equal
to the raw $X,Y$ comparator. If the late
supplement crosses separately, it needs two
transactions in addition to the three early
ones. Exporting an otherwise unnecessary
128-lane 32-bit view costs 512 B and has still
higher transfer demand. These are counts for
the declared interface, not Gemmini's actual
configured transaction timing.

A valid positive route can take the low residue
at a local full-width reader that the graph
already visits, or prove that its existing
narrow read is residue-sufficient on the
accepted domain. It must still reserve the
larger early hint and finish the late decoding.
If neither route applies, the ideal packed
storage comparison cannot justify the common
hint in the division-by-four example. This
identifies the useful placement for a future
integer vector implementation: next to the
wide value or under a proved conversion
contract, with no new wide wire transaction
introduced solely for the code.

## Several key centers in one physical attention tile

A center segment in the
[residue producer](COMPOSITION.md#writing-narrow-keys-before-a-tile-center-is-available)
need not be a separate matrix issue. Keep the
original key column order and pack multiple
segments into the same (N)-column tile. On entry,
decode a column's residue in the center that its
segment header names. The QK array sees a normal
dense operand of centered key values. It executes
one full contraction across the tile, since each
output column is an independent dot product.
Centers do not have to be equal for this issue.

For query row $i$ and key column $j$ in segment
$t(j)$, let $L'_{ij}$ be the centered score
including any matched fixed logit bias.
Compute the $s$ scalar offsets
$\beta_{it}=q_i^\top c_t/\sqrt d$ and restore
$L'_{ij}+\beta_{i,t(j)}$ in the existing row
epilogue before forming attention probabilities.
For finite integer scores, this restores the
same pre-softmax inputs whenever the original
dot and the split integer sums are all exact in
their representation and rescale occurs at the
same declared point. Thereafter one common
softmax row and one PV contraction can use the
same full key tile. If the epilogue instead makes
an independent softmax per segment, it must
preserve relative maxima and row masses using the
[online merge correction](COMPOSITION.md#correcting-tile-local-key-centers-at-the-online-merge).
Applying local normalization and concatenating
the results violates the reader contract.

**A placed inventory.** Consider a full tile
of 128 key columns and 128 channels, with
centers constant on four channel groups. Suppose
every column passed the INT4 admissibility check
and all headers can share one aligned allocation.
Retain 8,192 B of residues. Store one 16 B center
and a one-byte run endpoint per segment, so the
metadata take $32\lceil17s/32\rceil$ B when
aligned to 32 B. Even with $s=128$, the payload
and headers total 10,368 B, versus 16,384 B
for the exact INT8 key payload. This comparison
charges all segment headers and assumes
no extra copy of the input. It guarantees
fewer operand bytes on a packed storage path,
not fewer bytes on every internal wire.
If the matrix engine consumes BF16 or FP8,
reconstruct the exact small residuals into the
supported type before issue and charge that
local port at the expanded width. No INT4
matrix throughput is assumed for the
128-column device example.

During one tile, the loader must perform
16,384 small residue-to-residual subtractions
or fuse them into unpacking. The query producer
can compute four channel sums once per query
and reuse them across key tiles; this costs
124 additions per query when not already
available. Each row then needs at most
$4s$ scalar multiply-add terms for corrections
and 128 lane additions to form corrected
scores before the already counted softmax.
This is no additional QK or PV matrix issue.
If the vector unit has no spare lane-add
throughput, that stage can erase a timing
advantage even while the packed key traffic
falls.

**A deadline check for the scalar path.**
Let $a_i$ be the time when the headers and
query summaries for row $i$ are physically
available, and $d_i$ the last safe handoff
to its epilogue. Fix row order, assume a
dedicated correction path of $\omega$ terms
per tick, and budget
$c_i=\lceil4s_i/\omega\rceil$ ticks for
the $s_i$ relevant segments. Its earliest
row completion obeys
$F_i=\max(F_{i-1},a_i)+c_i$.
The path meets its uniform interface contract
exactly when $F_i\le d_i$ for all rows, with
table liveness and publication accounted for.
If rows arrive with period $P$ and their
summaries are available at least $c$ ticks
before handoff, $c\le P$ supports a
just-in-time serial correction schedule with
one active table and one handoff table.
For illustration, with four terms per tick,
a period of eight ticks and that lookahead,
up to eight segment centers fit without
adding row stalls. With more centers the
extra scalar work is compulsory for this
implementation, independently of array
occupancy. A globally valid center, a small
rank of relative centers, or a more capable
epilogue can improve that control.

The resulting device choice is conditional.
If the strongest fixed center already fits
the exact same low-bit operands, segmentation
adds headers and scalar work without reducing
key storage. If some tokens are wide, the
common narrow contraction requires another
paid route for them. If the hardware can
only issue or correct one center at a time,
separate padded matrix tiles can erase the
gain. The useful interface exposes segment
tags to a common matrix input and to the
epilogue, with a timed metadata and service
contract. These are constructive costs and
conditions, not a measured kernel advantage.

## What wide-K Winograd pairing would remove

The
[eleven-issue construction](COMPOSITION.md#combining-independent-winograd-planes-in-a-wider-k-issue)
folds the spatial inverse into exact
signed two-plane issues. For \(C=128\)
in the declared geometry, compare sixteen
K128 wide issues against eleven proposed
K256 byte-operand issues. Both sides retain
the same four exact N128 outputs and use
256 B per LHS issue, including padding.
Under the warm-weight local-inverse link
model the combined link traffic becomes
\(11\cdot256+4\cdot512=4864\) B per tile,
instead of 6,144 B. At 384 B/tick, matrix
issue requires at least eleven ticks and
the link requires at least thirteen.
This removes both original 16-tick lower
bounds. It does not by itself prove a
13-tick implementation.

A link-only placement at thirteen ticks
assigns two of three 128 B slots to LHS
during eleven issue ticks and uses the
remaining slots for the preceding tile's
outputs. There are seventeen available
return slots and sixteen are needed.
Attainment needs prepared concatenated
operands at those ticks and a result buffer
that can serve up to three link slots
during a non-issue tick. It also needs
the inverse update ports, known scale
alignment, context selection and one extra
bit of accumulator headroom under the
declared integer contract. Padding the
singleton uses half an issue without
producing extra information. The twenty-one
plane operands include five repeated
ones. On a cold path the prepared RHS
payload and residency can grow even
as matrix issues fall. A comparison
at the same physical capacity must price
these preloads and repeated reads or
show their reuse.

## A conditional thirteen-tick paired-plane calendar

The [wide-K inverse construction](#what-wide-k-winograd-pairing-would-remove)
admits a full periodic witness under an explicit
port contract. Use a constant matrix return
latency, one returned vector per issue and a
fixed 13-tick tile period. Issue the four
two-plane forms needed for the first corner
in ticks 0–3. Issue the singleton \(p_{22}\)
in tick 4, leave tick 5 without an issue,
and issue the remaining six forms in ticks
6–11. Tick 12 also has no issue.

The paired forms contribute only to one
spatial row or one spatial column of the
two-by-two output. Color the four output
accumulators in a checkerboard across
two independent signed update paths.
Each paired form therefore updates at
most one accumulator on each path in its
return cycle. The singleton contributes
to all four outputs. Update its top pair
when it returns, hold its vector in one
temporary, and update the bottom pair
one tick later during the corresponding
return gap. The first corner then becomes
locally ready on the singleton's first
update, and the next tile uses these same
accumulator paths after the final updates
have completed. The path requires signed
read-modify-write service for both
accumulators in parallel. In the exact
scaled 32-bit construction the per-output
sum remains within the established bound:
each output receives at most one composite
term for each triple. Thus it accumulates
a subset of its original signed plane
contributions without an extra rounding
boundary.

At 128 B link granularity, assign **one**
input slot on ticks 0, 5, 6 and 12, and
two on the other nine ticks. Tick 12
prepares the first half of the next
tile's first issue. Tick 5 similarly
prepares the first half of tick 6's
argument. The two halves fit the ordinary
256 B input latch. Each period sends
22 input slots and leaves 17 slots for
the 16 required output slots; output
service never needs more than two slots
in the same tick. The output link drains
a previously completed tile. Two
tile-sized egress buffers are sufficient
when completed vectors can be captured
from the inverse paths and the older
buffer can serve two output slots in
a tick. Use four working accumulator
vectors and one retained return vector
for the singleton. Startup, constant
return latency, a reserved route for
an early external consumer, and drain
after the last tile are separate from
the periodic witness.

The price of the reduced issue count can
also be characterized exactly in the fixed
two-plane issue class. With \(k\) issues
in the range \(11\le k\le16\), at least
\(32-k\) plane operands must be touched,
counting repeated operands. Each connected
support component that saves one issue
is a tree of \(s-1\) two-plane forms
with \(s\ge3\), hence touches at least
\(s+1\) operands. Every other component
touches each of its planes at least once.
There must be at least \(16-k\) saving
components, so the bound follows.
Combining any \(16-k\) of the five
disjoint triples attains it and leaves
the others as separate plane issues.
This gives a direct tradeoff between
available wide issues and extra physical
operands rather than an arbitrary
choice of one fused kernel.

For example, without deduplication a
prepared byte RHS stores 16 KiB per
C128/N128 plane operand. The eleven-issue
form uses 336 KiB of active prepared
coefficients compared with 256 KiB for
unfused byte operands, or 352 KiB if
every K256 context includes a full
padded half for the singleton. If the
336 KiB must cross the same boundary
once per \(M\) tiles, the 13-tick
link has room for only 128 B per tile
beyond the prepared activations and
outputs. Even ideal uniform amortization
then requires \(M\ge2688\).
For a 16-tick target the analogous bound
is \(M\ge269\). These are necessary
cold-bandwidth bounds for that explicit
programming path. Distinct upstream
weight storage, local sign reuse, cached
contexts or a different programming port
change the accounting. The 13-tick
witness assumes warm ready operands and
the specified two-way accumulator and
egress service, not that any existing
chip meets these assumptions.

## Which reduction widths benefit from pairing

For the
[higher-dimensional construction](COMPOSITION.md#paired-planes-in-higher-dimensional-winograd-tiles),
let each complete plane reduction have
length \(R\) and the matrix issue width
be \(K\). The ordinary static
transformed route at the **same**
operand width uses
\((3t+1)\lceil R/K\rceil\) issue fragments
for \(t\) triples and one singleton.
The paired construction uses
\(2t\lceil 2R/K\rceil+\lceil R/K\rceil\)
when each paired form is itself split
into standard K fragments. Thus its
increment is
\[
  t\big(2\lceil 2R/K\rceil-3\lceil R/K\rceil\big).
\]
For \(R=mK+r\), \(0\le r<K\), the
coefficient is \(m\) for \(r=0\),
\(m-1\) for \(0<r\le K/2\), and
\(m+1\) for \(r>K/2\). In the
complete-plane construction, positive
issue savings at fixed hardware width
therefore require \(0<R\le K/2\).
A comparison against a wider-word
baseline with a smaller K width is a
different comparison. Both must be
shown when the ordinary narrow plane
route is numerically legal.

A residue-only variant issues the
\(mK\) prefix of every plane separately
and applies the paired construction
only to its nonempty short tail
\(r\le K/2\). It then saves \(t\)
issue fragments compared with ordinary
per-plane tail handling, under
exact additive continuation. This
does not pretend to compress all
reduction chunks. It must charge
keeping the separate prefix state
or distributing the partial inverse
early, plus matching scale and address
constraints. If \(r=0\), even the
tail opportunity disappears in
this model.

As a rejection test for deployment,
the archived [Wan temporal weight-headroom
screen](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/2026-11-30-wan22-temporal-weights.md)
compares temporal-only F(2,3) after
spatial im2col with a spatial plus
temporal transform and tests prepared
weight eligibility. On the existing
C256 temporal-only decoder shape,
the spatial tap reduction is
\(R=9\cdot256=2304=9K\) for \(K=256\).
Even granting exact compatible weights,
the proposed temporal pairing needs
45 issue fragments whereas ordinary
temporal planes need 36 at that width.
It should not replace that static
route on an issue-count justification.
Spatial transforms change \(R\) and
the eligibility of weights, so the
same rejection cannot be imported
unchanged. Conversely, archived
INT6/INT7 weight eligibility does
not certify activation widths,
late scale alignment or a shared
service advantage for the new route.

## Decoder shapes that survive the narrow-route screen

The [archived decoder geometry](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/statistics/2026-11-30-decoder-geometry/README.md)
contains complete meta-execution call lists
for SDXL and SANA-Sprint decoders. Filter
to marked spatial Winograd shape candidates
with groups one, and use the proposed
K256/N128 issue geometry at the same byte
operand width for ordinary and paired
planes. Among exact C128/N128 calls,
five SDXL and six SANA-Sprint calls produce
1024 by 1024 output maps. Their recorded
direct-equivalent MACs sum to
773,094,113,280 and 927,712,935,936.
These are approximately 14.8% and 22.2%
of each decoder profile's matrix-plus-
convolution MAC total, respectively.
These shares count arithmetic in the
decoder only. Meta execution has no
activation or weight-range evidence.

First choose **decoder.up_blocks.0.1.conv1**
of the archived SANA-Sprint decoder, or the
same-shaped SDXL **decoder.up_blocks.3.resnets.0.conv2**
as a transfer case. They are dense
stride-one spatial three-by-three convolutions.
For a matched output batch and fixed
separate output windows, ordinary narrow
Winograd needs sixteen K256 issues,
full plane pairing needs eleven,
and dense narrow direct needs
\(4\lceil9\cdot128/256\rceil=20\).
The direct first corner and the paired
first corner both need five issues
in this accounting. The declared 13-tick
paired periodic witness has stronger
port and readiness assumptions than
this geometry screen.

The small input-channel boundary layers
fail the same direct control. For
C4 in SDXL and C32 in SANA-Sprint the
four-window direct counts are four
and eight, below eleven. The separate
three-output C128 layers have a
different output mapping. For the other
profiled candidates with C256, C512 or
C1024, K256 reductions have no short
tail. Thus these shapes do not offer
the same folding opportunity.

A similar rejection emerges for
the [Wan weight-shape table](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/2026-11-30-wan22-temporal-weights.csv).
Its spatial-plus-temporal screen has
29 layers with reduction 256, 512
or 1,024 and one C48 input convolution.
The latter has room for paired
3D Winograd: 43 issues instead of
64 independent full-transform planes.
But the screened K256 control with
the spatial transform and **direct
temporal** reduction uses 32 issues:
for each of sixteen spatial
planes, issue two temporal outputs
with reduction \(3\cdot 48\) fitting
in one issue each. Thus the sole
whole-plane candidate in that
profile fails this partially
transformed static comparator on
issue count. The prepared INT6
weight check passes the recorded
groups there. The 2D choice and
3D rejection remain structural
until source scales and tolerances
are evaluated on model inputs.

## Finite execution gate for the paired tile

The [hosted finite paired tile check](https://github.com/Vokerlee/tensor-inference-experiments/blob/9e8ae585ca246e919084f4c61cbf5e6bd727b8b8/reports/statistics/2026-12-21-paired-winograd-tile/README.md)
verifies sixteen inverse basis inputs and four
constructed signed C128/N128 convolution tiles.
The explicit concatenated dots reproduce direct
and ordinary transformed integer convolution
exactly under the scaled integer arithmetic.
The first five forms reproduce the first corner.
The separate scale test accepts compatible
dyadic shifts and refuses a case that
would overflow the signed byte operand.

The hosted slot check retains eleven issues and
a 13-tick warm period with the declared inverse
ports and two egress tile buffers. A second link
calendar also removes the inter-tile half-vector
prefetch: use two LHS slots in ticks 0–4 and
7–11, one in ticks 5 and 6, and zero in tick
12. This starts and ends with an empty latch.
It exactly fits the required sixteen output
slots when the egress path can issue up to two
per tick. With a fixed three-tick result delay,
the first corner is locally ready at tick
seven. A separate slot is required if an
external early reader needs that result at
the same time; the tested return calendar
drains a previously completed tile.

The [archived SANA packed-complex execution](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/2026-12-08-packed-components-receiver.md)
is the relevant prior implementation control.
It already concatenates component operands
and preserves decoder words for the standard
complex two-dot embedding. Our finite check
concerns real F(2,3) inverse columns and the
eleven-issue lower bound, not novelty for
concatenation as a hardware technique.
Published SANA receiver capsules contain
metadata and numerical ledgers but do not
supply the raw paired activation patch and
weight bank needed for this new layer test.
The hosted experiment therefore leaves
native SANA numerical acceptance, operand
preparation, and measured device time open.

## Preparing paired operands without a full transform each tile

For a fixed spatial tile column, consecutive
two-by-two Winograd tiles advance by two source
rows. Their four-row vertical patches overlap
in two rows. A separable input transform can
retain the four horizontal transformed vectors
for each of those two rows. Preparing the next
tile then requires eight horizontal vector
additions for its two new rows and sixteen
vertical additions for the plane values.
For a run of \(M\) vertical tiles in one
column the exact operation count of this
construction is \(24M+8\), compared with
\(32M\) for recomputing the whole separable
transform per tile. The first tile still
requires all sixteen horizontal operations.
This is input-transform reuse, independent
of the output inverse grouping.

The paired issue graph of the
[eleven-issue construction](COMPOSITION.md#combining-independent-winograd-planes-in-a-wider-k-issue)
consists of five length-two paths on plane
variables and one singleton. Assign the
centre of each path to one read bank
and both leaves to the other. Reverse
the assignment for two of the five
paths and place the singleton in the
smaller bank; there are eight plane
vectors per bank. Each paired issue
reads one from each bank. This gives
a duplicate-free prepared-data layout
despite five repeated operand uses.
It does not reduce the actual
twenty-one reads at issue.

A conditional next-tile feeder uses
two vector add lanes, with four
vector operand deliveries per tick
in the general case. Compute the eight
new horizontal values in four ticks
with the two new raw rows already
staged. Compute sixteen vertical
values in eight more ticks, producing
one value for each bank per tick.
After the horizontal phase every
vertical form is ready, so this
production ordering is legal.
Use separate read and fill halves
of the plane banks: the consumer
reads two words from the current
tile while the transform writes
two for the next. At C128 and one
byte per intermediate element,
the two plane halves total 4 KiB
and the sixteen live horizontal
vectors require 2 KiB. Only eight
of those horizontal vectors survive
to the next tile. The two new
raw rows have eight source vectors
per tile column, or 1 KiB at the
same byte width, with staging and
ports charged separately. The scaled
integer source forms fit a byte in
the [finite-width example](COMPOSITION.md#finite-width-cost-of-streaming-the-partial-inverse).
This construction leaves one of the
13 ticks unused by the input adders.
It assumes separate raw and horizontal
operand service, ready scales,
next-tile source availability and
prepared weight pairs. It does not
advance the first result of a tile
whose full source window lands only
after that preparation must start.

The external comparison needs a
narrow ordinary baseline that may
suppress its padding. At C128/K256,
if an interface sends only the
nonzero input words, ordinary planes
consume \(16\cdot128=2048\) B of LHS
traffic; paired forms consume
\(21\cdot128=2688\) B even when
the singleton sends only its
nonpadding half. Both add 2048 B
of spatial returns. Under these
packing assumptions the necessary
steady floors in ticks are
\[
  \max(16,4096/\beta),\qquad
  \max(11,4736/\beta)
\]
for ordinary and paired,
respectively, from matrix and
shared-link service. At
\(\beta\le296\) B/tick the paired
floor cannot beat the ordinary
floor. With integer periods a strict
improvement over sixteen needs
at least \(4736/15\) B/tick even
in this warm, ready-source model.
At 384 B/tick the
[verified padded paired calendar](#finite-execution-gate-for-the-paired-tile)
already fits thirteen ticks, so the
ideal padding suppression in the
ordinary route does not erase its
matrix floor of sixteen for this
geometry. These comparisons assume
the same output batches and one
complete N128 vector per issue.
They do not infer savings from the
unique byte count in the plane
banks, or cover a matrix mapping
that performs multiple independent
reductions in one issue.

## Shared late pairing with a common inverse accumulator basis

The [inverse-state derivation](COMPOSITION.md#which-early-inverse-state-is-needed-for-late-partner-choices)
shows that a simultaneous partner switch of
the three early row triplets does not need
another retained vector while all four
partial outputs remain live. A concrete
inverse implementation need not correct
the old accumulators at the instant of
the switch. Let \(y\) be the default
early inverse state in spatial order
\((00,01,10,11)\). In the switched mode
the same early forms contribute
\[
  M y=(y_{00},\ y_{00}+2y_{01},\ y_{10},\ y_{10}+2y_{11}).
\]
Keep a common integer state
\(z=(y_{00},2y_{01},y_{10},2y_{11})\).
The default mode decodes \(z\) by
halving the right column; the switched
mode decodes it by adding left to
right. In the exact model the
default divisions are exact, and
the switched path does not divide.

A late form with complete spatial
coefficient vector \(c\) has \(c_{00}=0\)
in both modes. Accumulate it into
the common state with coefficients
\[
\begin{aligned}
 &(0,2c_{01},c_{10},2c_{11})&&\text{in the default mode},\\
 &(0,c_{01},c_{10},c_{11}-c_{10})&&\text{in the switched mode}.
\end{aligned}
\]
The late row-triplet forms touch the
right column. The remaining forms
touch the bottom row. Both masks
stay within those supports after
this change of basis, so both modes
keep at most one update on each
checkerboard accumulator bank per
paired return. The early updates
keep the same supports as before,
with doubled coefficients in the
right column. Under the declared
fixed-point representation this
uses signed shifts and additions,
and still needs a finite-word
range check for the scaled
coordinates. For instance, the
prior bound \(36 C X W\) per
primitive plane and at most
twenty-one plane uses with coefficient
magnitudes at most two gives the
conservative bound \(1512 C X W\)
before egress conversion. At
\(C=128,X=W=7\) this and its
two-term sum fit signed 32 bits.

At egress the switched mode needs
two vector additions, one per output
row. Each addition reads one vector
from each inverse bank. If only
one read per bank can be used
in a tick, reserve two final
conversion ticks once the last
paired return update is complete.
With eleven issues laid out as in
the [warm tile calendar](#a-conditional-thirteen-tick-paired-plane-calendar),
the last update uses the phase
corresponding to issue tick eleven.
The two serial conversion ticks
then fit before the next tile's
return phase with period fourteen.
Use the earlier thirteen-tick
link pattern with one idle tick
added and a completed-tile drain
phase after conversion. No extra
plane issue is needed. At period
thirteen, the same conservative
non-overlapped ordering leaves
only one conversion tick; retaining
thirteen would need overlap or
additional read/capture paths.
This is a sufficient calendar
under the given feed and port
conditions, not a lower bound
against every possible fused
egress implementation.

Keeping the early left corner
available locally until egress
conversion is part of the proof.
An early external consumer can
receive a copy, but reclaiming
the accumulator before conversion
changes the state constraint.
Only the shared row-triplet choice
has the displayed common basis;
the [independent-mode rank
bound](COMPOSITION.md#which-early-inverse-state-is-needed-for-late-partner-choices)
requires more information.
The late scale signal and both
prepared weight routes must fit
the same matrix issue deadline.
The construction specifies a
small change to the inverse and
egress stages that can support
the choice without live-plane
migration. It does not show
that a trained layer more often
benefits from that choice or
that its scales arrive on time.

## When the same error budget favors different cut placements

Use two candidate convolution lowerings with
the same transform, fixed scales and receiving
error budget. One stores pre-transform codes
and forms the transform on integers without
another quantizer. One stores high-precision
source words and quantizes after the transform.
The [finite-cell test](COMPOSITION.md#exact-rounding-transfer-error-on-a-finite-code-cell)
can establish that both meet a common tolerance
relative to the post-transform quantization
route. Use a matched external reference instead
when its error differs from that route.

Let \(W\) be the number of simultaneously
live source words in a fixed window order.
Let \(b_E,b_L\) be their respective stored
widths, and keep metadata, banking padding and
other live allocations explicit. If all other
window storage costs agree and
\(W b_E\le C<W b_L\), only the early route
can fit the window capacity \(C\) in that
order. Conversely a width-limited output port
can favor the late route. For example, an
integer transform row with four coefficients
in \(\{-1,1\}\) acting on signed byte
magnitudes up to 127 has full-envelope
magnitude 508. Ten signed bits cover it.
A byte container is insufficient without
a range constraint, more rounding or another
encoding. With 16-bit containers, each produced
integer activation takes two bytes, compared
with one byte for the late byte code. This
growth follows from the integer intermediate
domain. It is not a claim about a fixed
precision mode of the target matrix array.

In an isolated pipelined model, suppose stage
resources are independent and an idle
allocation can be retained between repeated
tiles. Let \(p_E,p_L\) be the initiation
intervals with every remaining stage except
the transform-to-matrix link accounted for.
The link has \(\beta\) bytes per tick and
must serialize \(s_E,s_L\) bytes per tile,
including scales, alignment and any spill.
With fixed per-tile link service and enough
handoff storage for its periodic schedule,
the steady periods are
\[
  P_E=\max(p_E,\lceil s_E/\beta\rceil),\qquad
  P_L=\max(p_L,\lceil s_L/\beta\rceil).
\]
Each term is a throughput lower bound and
the isolated stages admit initiation at the
maximum, shifted by their fixed stage
latencies. Charge the corresponding first-tile
latency separately. If stages share DMA
ports, banks or compute, the max formula can
be a strict relaxation. If stall-dependent
window lifetime changes \(W\), compute each
route's live set independently before
testing its capacity.

This gives a direct conditional reversal
with the same numerical tolerance. In a
small window store with the port to carry the
expanded codes, early rounding can be the
only feasible one of the two routes. Increase
window capacity and hold the link fixed with
\(\lceil s_E/\beta\rceil>P_L\); late
rounding now has the shorter period whenever
its window and first result fit the deadline.
The reverse choice requires neither an
energy assumption nor a new quantization
rule. A third route with fused code packing
or recomputation must be included before
claiming a device optimum. Transform order,
joint port service and receiver reachability
remain part of one feasible schedule.

## Pricing correction reads against a fixed deadline

The [integer interval result](COMPOSITION.md#when-a-smaller-correction-needs-a-later-read)
gives an observable width requirement
for a scalar sum. At a candidate deadline,
give each still-eligible source word a
value equal to its contribution width.
Subtract from the available slots all
reservations for ordinary consumers.
In a banked model with a fixed bank
per word, allowed ticks per word and
global and bank read quotas per tick,
construct one weighted assignment.
Match each chosen word to at most
one legal bank and tick slot. Each
bank and tick slot has the remaining
bank quota and each shared tick has
the overall quota. This is a
max-cost integral flow through word,
bank-tick and shared-tick nodes.
Its value is the maximum removed
width before the decision. Include
fixed visibility or accumulation
latency by removing slots whose
value would arrive too late. More
complex accumulation conflicts
require their own service schedule.

With free decoder centers, the
deadline is feasible just when
that value is at least the
initial total width minus twice
the tolerance. If a static plan
must also fit \(H\) distinct
decoder centers, use the fixed-set
count instead of the width-only
condition. In this independent
interval model, writing
\(V=\sum_i w_i\) for the initial
width and \(W\) for the residual
width gives the condition
\[
    W\le2d
    \quad\text{and}\quad
    V-W+1\le H(2d-W+1).
\]
It is monotone as reads remove
more width: for \(H\ge1\), moving
one unit from the unread width to
the observed width increases the
available covering count by at
least the extra observed value.
The maximum-width feasible read
set can therefore also test both
constraints for a static plan.
If the center values are prescribed
in advance, count feasibility
alone is insufficient.

This yields a concrete comparison
between reading late source words,
publishing an already computed
partial sum and encoding a larger
correction while fewer words are
available. Move to a hardware
decision only after accounting
for the accumulator, message
allocation and transport. Exact
threshold semantics cannot trade
read width for reconstruction
tolerance unless the graph
output contract itself permits
that change.

## When two readers must share an aggregate route

Use the [prefix path test](COMPOSITION.md#selecting-interval-observations-by-paths-between-prefixes)
for targets \([1,2]\) and \([1,3]\).
Both must be exact at one common cut.
Assume every source has strictly
positive width. Restrict the example to
the five aggregate records shown below.
Each becomes ready at time zero. One
port serializes its entire indicated
service, one fixed-size slot retains
each delivered record through the
common cut, and a separate receiver can
perform its additions after the cut.
Its latency and output service are
the same budgeted stage for both
routes. There are no earlier
partial reads, replacements or
extra aggregates in this example.

| Aggregate | Prefix endpoints | Port ticks |
|---|---|---:|
| \(x_1+x_2\) | 0 and 2 | 3 |
| \(x_1+x_2+x_3\) | 0 and 3 | 3 |
| \(x_1\) | 0 and 1 | 3 |
| \(x_2\) | 1 and 2 | 1 |
| \(x_2+x_3\) | 1 and 3 | 1 |

The individual cheapest route for
either reader is its direct
three-tick record, compared with at
least four via prefix one. Their
union takes six port ticks and
two live slots. Publishing the
three records incident to prefix one
takes five ticks and three slots.
The first reader adds \(x_1\) and
\(x_2\); the second adds \(x_1\)
and \(x_2+x_3\). No connection
from prefix zero can omit all
three-tick edges. With a single
three-tick edge, both other
terminals need the two one-tick
edges. With two three-tick edges,
the six-tick cost is unavoidable.
Hence at a five-tick cut the
common route is feasible with
three slots and infeasible with
two under this retention rule.
At a six-tick cut, two slots
suffice for the direct route.
This is a numerical match and a
service-and-storage reversal in a
finite model. If the receiver can
consume early and update its
outputs in place, the retention
premise must be checked again.

The archived [Wan grant comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
uses real arrival cases and a modeled
shared port with setup ticks, striped
banks and last use. In that calendar,
aggregate edge eligibility must be
checked against actual ingress and
competing reads. The replay does not
contain the five records above.
It supplies a control for service
assumptions, with no evidence of an
aggregate-route speedup in Wan.

## When output backpressure restores the retained state

Revisit the
[five-record model](#when-two-readers-must-share-an-aggregate-route)
using the same shared route but remove
the requirement to keep every arriving
record until a common cut. Let
\(x_1,x_2,x_3\) be independent codes
in \([0,Q]\cap\mathbb Z\) with
\(Q=2^B-1\). Use exact widened
integer arithmetic. The first
receiver requests \(x_1+x_2\)
and the second requests
\(x_1+z\), with \(z=x_2+x_3\).
Here \(z\) is the supplied late
aggregate. There is no available
read of the source records after
they cross the port.

The shared port sends \(x_1\)
during \([0,3)\), \(x_2\) during
\([3,4)\) and \(z\) during \([4,5)\).
An independent vector stage accepts
one operation per tick, with one
tick to output. It forms the first
output from ticks four to five
and the second from five to six.
When the respective consumers
accept them at ticks five and
six, one persistent \(B\)-bit
common record suffices across
these operations. The adder takes
a \(B\)-bit first tail and a
\((B+1)\)-bit second tail. An
output needs as many as
\(B+2\) bits, including the
first output stage's handoff
if implemented with a shared
wide register. These operand
and output registers are
explicit service storage
in addition to the persistent
record. The calculation does
not charge the transient
registers only to the route
that happens to need a prefix.
It assumes one new arrival
can be captured at the tick
when the previous result is
accepted. The writer is free
after five service ticks.
The direct route uses six
writer ticks, even if it
can bypass the adder for
its final output.

**Blocked output.** Consider
the cut after both initial
records have crossed the
port and neither output has
been accepted, while \(z\)
is still future. Keep the
same irrevocable observations
and permit any representation
of the retained state,
including output and operand
latches. Fix the future
aggregate to \(z=Q\) by
choosing \(x_3=Q-x_2\),
which is attainable for every
pair \((x_1,x_2)\).
The two pending exact outputs
then determine that pair:
\(x_1\) follows from the second
and \(x_2\) from the first.
All \((Q+1)^2\) possibilities
must remain distinguishable.
Therefore \(2B\) bits of
data-dependent state are
necessary. They suffice in
information by keeping
\(x_1\) and \(x_2\).
That representation may need
to postpone or repeat the
first add, so sufficiency
at a particular output tick
still requires a schedule.
A blocked output cannot
be declared retired just
because its addition already
ran. A queue can move its
state outside the window
store, but its capacity and
handoff remain real costs.

**Effect of a nonlinear reader.**
If the first receiver instead
needs only
\(\min(x_1+x_2,H)\) for
an integer \(H\ge0\), while
the second is unchanged,
the exact number of states
at the blocked cut is
\[
  \sum_{a=0}^{Q}
  \left(1+\min(a+Q,H)-\min(a,H)\right).
\]
For fixed future \(z=Q\), the
second output distinguishes
each \(a=x_1\). Within that
group, the first reader
takes every integer from
\(\min(a,H)\) through
\(\min(a+Q,H)\). This is
a matching lower bound
because the encoder can
retain just \(a\) and the
clipped first value, which
suffice for any attainable
future \(z\). A dense
encoding needs the ceiling
of the base-two logarithm,
with packing and decoding
priced separately. This
recovers \(2B\) bits once
\(H\ge2Q\) and requires
only \(B\) when \(H=0\).
Thus the same backpressure
and the same matrix-path
records can impose different
retention requirements solely
through a downstream vector
operation. Sending an
unclipped intermediate to
another reader would reinstate
its obligation.

This is a fixed-arrival
application of the distinction
between
[exact information across cuts](COMPOSITION.md#one-retained-record-across-output-deadlines)
and a physical service witness.
If the scheduler may avoid the
cut by delaying the second
source record, retain it
upstream or replay it later,
price those routes before
applying the lower bound to
a whole device.

## When a conditional copy cannot preserve both branches

Consider a format decision at which a success
can overwrite data still owed to an exact later
reader. A decision-time copy must read each
old beat before its last permitted source slot.
With a nonpreemptible copy that stages one beat
and completes backing before the first overwrite,
a sufficient fixed-calendar test is a continuous
free window of the charged copy length before that
overwrite, together with the staging and backing
allocations. If the overwrite can move, require
the new output times to meet their contracts.
If the copy can be interleaved by beat, a
separate test of beat dependencies and staging
lifetimes can permit a smaller free window.
A rejected format can keep its source numerically
intact yet still miss a deadline if its late
reader and the fallback use the same physical
port. Both success and rejection therefore need
a joint continuation with the same arena and
remaining calendar.

The [conditional GRN capture replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/df5a20b0853db9216ea8423994a0f4ab58d4ed0e/reports/statistics/2026-12-21-grn-decision-copy/README.md)
reuses saved data and the constructed exact
side reader from the
[early-capture control](https://github.com/Vokerlee/tensor-inference-experiments/blob/738843fe1dc0137fcc865f828c0ab6ee84d4e848/reports/statistics/2026-12-20-grn-late-reader/README.md).
The source head occupies 512 B. Copying it
uses two result-port read beats and two
serial backing-write beats. The new copy
starts at certificate completion, before
the two-beat destructive record write.
It is not started after the logged commit
event. Across eight accepts, this serial
shift spends four of the original fourteen
ticks of lead on each FC2 output. The shared
arena peak rises from 49,408 B to 49,664 B
because the staging beat overlaps the
projected pair. A dedicated 256 B latch
restores the original local peak with
its own storage cost.

The four reject cases still fail the original
output contracts with that dedicated latch.
Copying on reject delays both outputs by
four model ticks. Keeping the original
head for a resident side read preserves the
first output but delays the final output
by three. Thus the original early-copy
control remains feasible where the three
decision-time policies fail. These outcomes
hold for the prescribed serial copy, fixed
receiver schedule and immutable read of
original values. They do not exclude an
existing exact read feeding the backing
write, a separately scheduled backing
port or an earlier release of the projected
pair. Those alternatives require a new
service and ownership witness before
being treated as cheaper.

## When forwarding a paid read still needs a queue

An exact value can be duplicated at its
producer or at a read already required
by the main graph. On a fixed primary
calendar, take unit-size beats with
ordered release times \(a_i\) at the
forwarding point, one ordered backing
writer and a common deadline. Let
\(w_i\) be the start of the first free
write slot at or after both \(a_i\)
and completion of the previous write.
Greedy placement minimizes every
completion time by induction. At
integer tick \(t\) the holding queue
must count the beats with
\(a_i\le t<w_i+1\), including the beat
being written. Greedy choice also
minimizes this occupancy pointwise
among schedules of the same stream
on that port. If this occupancy plus
fixed arena allocations exceeds
capacity, a later schedule of those
same beats cannot cure the excess.
Accounting changes if the writer
can consume a beat without a holding
slot or if the original source
lease extends through delivery.

The [GRN forwarding replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/5775998c15d1be28acc69c3835b103afe8b5bd42/reports/statistics/2026-12-21-grn-read-forwarding/README.md)
keeps the original endpoint calendar.
A copy from the producer's exact
published output places both backing
writes in ticks 24 and 25. Holding
both words transiently needs 512 B.
At this early event the arena has
that slack in all twelve cases,
with unchanged peak 49,408 B.
The forwarded route avoids two
serialized source reads and retains
the original output times. It
requires a physical fork of the
already produced values.

The rejected path can instead tap
the main consumer's two exact
head-read beats. The shared writer
cannot drain the first during the
second read, and a 512 B FIFO then
raises the local peak to 49,664 B.
There are enough write slots before
the side deadline. The failure is
the simultaneous resident state.
A separate backing write channel
can drain one beat while the other
is read, giving 256 B FIFO and the
original peak. The channel is an
additional service resource. This
is a conditional alternative to
the producer fork, not a faster
measured device.

On acceptance, a different
conditional layout keeps the
aligned 512 B compact packet
inside the departing 1,024 B
projected-pair extent and uses
256 B of its retired space
for capture. The calendar
fits 49,408 B and remains ten
ticks earlier than matched raw,
four ticks later than early
capture. This assumes packing
and retirement by certificate
completion with no extra
copy or live reader of the
reused subrange. The overlay
prices the lifetime and service.
It does not establish those
implementation properties or
repair the late shared-port
rejection on its own.

## Joint selection of forwarding and write slots

Consider a fixed primary calendar and a
set of named unit beats required at one
destination by the boundary \(D\).
Beat \(i\) can be tapped without changing
the primary events at any tick in
\(R_i\subseteq\{0,\ldots,D-1\}\).
Those events expose the same exact
word for its destination address.
At tick \(t\), the leftover staging
capacity in units of one beat is \(b_t\)
and the destination can accept \(c_t\)
writes after other reservations.
Arrivals must hold staging space
during their write tick, with space
released before arrivals at the next
tick. Beats can be issued in any order
to their distinct addresses. Tapping
itself has no competing service in
this model.

**Exact selection.** Use a time-expanded
flow. The source supplies one unit to
each required beat node. That node can
choose any incoming-staging vertex
\(v_t\) for \(t\in R_i\).
The arc from \(v_t\) to the
post-allocation vertex \(u_t\) has
capacity \(b_t\). From \(u_t\),
a write can go to the sink
with capacity \(c_t\), or retain
the beat on an unconstrained
arc to \(v_{t+1}\) if \(t+1<D\).
An unconstrained arc can have
capacity larger than the total
number of beats. A flow that
saturates the source realizes
precisely a valid route. Each beat
chooses one tap, occupies every
intervening staging slot including
its write tick and reaches its
own address. Conversely every
schedule traces such paths.
Integral capacities give an
integral solution and path
decomposition recovers the named
beats. The construction extends to
per-tick admission quotas by having
new taps pass through a separate
quota arc before they meet carried
beats.

**Which time sets certify failure.**
With no separate tap quota, define
for any tick set \(P\)
\[
  m(P)=\#\{i:R_i\subseteq P\},
  \qquad
  k_t(P)=
   \begin{cases}
     \min(b_t,c_t), & t=D-1\ \text{or}\ t+1\in P,\\
     b_t, & \text{otherwise}.
   \end{cases}
\]
Then a complete transfer is possible
if and only if for every \(P\)
\[
                m(P)\le\sum_{t\in P} k_t(P).
\]
To see this, fix the source side
of a cut on incoming-staging nodes
to be the ticks in \(P\).
Put each beat node on that side
precisely when all its tap options
lead into \(P\); doing so avoids
cutting its unit source arc.
At a tick in \(P\), one can cut
the staging arc. The alternative
is to keep \(u_t\) on the source
side and cut the write arc, which
is allowed only at the last tick
or when its carry stays in \(P\).
Each such choice is independent
given \(P\). At ticks outside
\(P\) there is no advantage to
keeping \(u_t\) on the source side.
This gives the displayed cut cost
plus the number of untrapped beats.
The max-flow/min-cut condition
proves sufficiency. It also
provides a concrete violated time
set when a feasible schedule
does not exist. Repeated observation
opportunities can make a disconnected
time set decisive.

**Constructed checks.** With three
ticks and \(b_t=c_t=1\), consider
beats with tap sets \(\{0,1,2\}\),
\(\{0,1\}\) and \(\{1,2\}\).
Taking all earliest taps overflows
tick zero. All latest taps overflow
tick two. A joint assignment taps
the second beat at zero, the third
at one and the first at two, with
immediate writes. In a separate
case all three beats have tap set
\(\{0,2\}\) and the same capacities.
Every contiguous tick set passes
its inequality. The set \(\{0,2\}\)
traps all three beats but has
capacity two. Increasing only the
first staging capacity to two
allows the first pair to be
carried across the gap and drained
over ticks zero and one. Increasing
only write service at tick two
leaves one staging slot there
and does not resolve that cut.
The example distinguishes a
buffer change from a port change
at identical data and deadline.

This test combines alternative
capture events with the
[fixed-calendar FIFO bound](#when-forwarding-a-paid-read-still-needs-a-queue).
It does not replace the primary
matrix and vector schedule. If
individual deadlines differ,
an anonymous aggregate sink count
can deliver the wrong beat early.
For example a beat required
after tick zero that can only
be tapped at tick one cannot be
made timely by writing a different
beat at zero. Fixed-order output,
unsplittable multi-beat records
or a physical FIFO with additional
head-of-line constraints likewise
require explicit handling.

## Carrying Winograd rounding phase in a result word

For a paired form, order the repeated
plane first in K and let \(t\) be its
signed partial sum. It appears with
a plus sign in one paired issue and
with a minus sign in the other.
Let \(s\) be the complete sum and
\(r=t\bmod4\) its nonnegative
residue. The
[separate-plane rounding contract](COMPOSITION.md#what-the-winograd-inverse-can-infer-about-plane-precision)
can be decoded after that pair
returns, without a second full-width
accumulator result. With \(Q\) rounding
to even integers using nearest-even on
ties, set \(\eta=(0,-1,0,1)\).
The desired contribution of the
two separately rounded operands is
\[
              s+\eta[r]+\eta[(s-r)\bmod4].
\]
Both correction terms depend only on
the low two bits. The decoder need
not materialize either original
accumulator to produce this form.

**Return word bound.** Send the
integer \(4s+r\) in one binary32
word. Euclidean division and
remainder recover \(s,r\) also
when \(s\) is negative. With the
proposed symmetric INT8 code
path and \(K=256\),
\[
     |s|\le 256\cdot127^2=4{,}129{,}024,
     \qquad
     |4s+r|\le16{,}516{,}099<2^{24}.
\]
Each dot partial sum is also an
exact binary32 integer by its
absolute product envelope. For a
general \(q\)-bit tag and a
bound \(|s|\le U\), the sufficient
return condition is
\(2^qU+2^q-1\le2^{24}\).
For unrestricted integer sums and
tag values in those ranges it is
also necessary for this numeric
packing once a nonrepresentable
integer is reached. The symmetric
byte envelope supports two bits,
without a guarantee for three.
The return uses a mode agreed
by the encoder and inverse
receiver. Arithmetic consumers
must decode it before using the
number as an ordinary sum.
Common dyadic product scaling
and finite source accumulation
must already satisfy the paired
dot's arithmetic contract.

In the identical separate-plane
reference each rounded plane
result is even. For the signed
unit inverse coefficients and
C128, each output corner uses
nine plane terms with envelope
\(128\cdot127^2\) per term.
Each paired form contributing
to a corner uses exactly the
two original plane terms it
replaces there. The matched
inverse sum and its partial
sums are therefore even with
magnitude at most
\(9\cdot128\cdot127^2=18{,}580{,}608\).
This exceeds \(2^{24}\) but
lies below \(2^{25}\), where
all even integers remain
representable in binary32.
It does not justify exact
accumulation of unrestricted
unrounded integers in that
larger range.

**Stage compatibility.**
The
[phase-return control](https://github.com/Vokerlee/tensor-inference-experiments/blob/a0b2f616586cd8f13f5a6d6707038c605d5679ab/reports/statistics/2026-12-21-winograd-phase-return/README.md)
reproduces the 13-tick
abstract period, eleven
issues and sixteen output
slots if the tag is tapped
within the issue and
decoded within existing
inverse input service.
The first corner remains
ready at tick seven under
that premise. Adding one
tick only on tagged paths
instead produces two bank
conflicts at tick seven.
Delaying all returns
uniformly removes the
conflicts in the update
calendar and shifts first
corner readiness to tick
eight. The original slot
comparison does not measure
the altered decoder.
It assumes the next stage
can accept the form in its
stated slot and the new
order within K can be
supplied without another
input-port conflict.

Tap both paired returns
and the inverse requires
no tag state lasting from
one return to the next.
This still needs a local
snapshot from the K seam
to each tagged return,
two bits per live tagged
dot context. Tap only the
plus form and the minus
receiver can infer the
signed tag by negation
modulo four. This saves
five taps per modeled tile,
but all five tags are
simultaneously live for
one cut of the same
calendar. That requires
160 B over 128 lanes
before physical alignment,
on top of the tags
still at their dot
contexts. A partial sum
recomputed by another
dot is outside this
candidate. This gives
a testable design
alternative in the
accumulator and vector
interface under a matched
rounded reference. It
does not establish native
INT8 support, tag capture
or timing on the target
chip.

## Fusing the shared Winograd correction into one corner update

The [joint transform-phase result](COMPOSITION.md#one-shared-phase-in-the-scaled-integer-f23-basis)
can replace repeated triple
tags with one bit per lane.
Attach it to \(S_1\),
the second paired return.
The numeric transport can use
\(2S_1+\text{bit}\), with
exact integer binary32
representation under the
[symmetric byte envelope](#carrying-winograd-rounding-phase-in-a-result-word).
No full return word is added.
This still assumes a K seam
tap for the middle reduction
and no extra data readiness
penalty from reversing the
two halves of that pair.

In the 13-tick abstract
calendar, the required
returns \(S_0,S_1,S_2,T\)
are visible at ticks
three, four, five and six.
The last update of each
corner is at tick seven,
twelve, fourteen or fourteen.
For the first corner a
correction determined by
the fourth return must
fit a one-tick decision
window before the normal
final update. It can be
added to that update rather
than demanding another
bank write. The claim is
conditional on this fused
update service and the
existing operand readiness.
It does not prove a
new physical cycle time.

One retained implementation
keeps a two-bit partial
horizontal residue, the
plus return's low two bits
until the vertical parity
is found, and the one
phase bit. After the
vertical selector is known,
the retained pieces are
the horizontal residue,
vertical selector, odd
enable and sign.
At most five retained bits
per output lane suffice
across the return events
in this implementation,
or 80 B for 128 lanes before
alignment. This count excludes
the usual pipeline latches
and the internal dot tag
before its return. After
choosing the correction,
only its enable, sign
and corner remain.
The [hosted control](https://github.com/Vokerlee/tensor-inference-experiments/blob/9f12e5a1e6bb16b44c8754359d2624f3f0d543bf/reports/statistics/2026-12-21-winograd-joint-phase/README.md)
uses the abstract release
calendar to check this
window and the exact
rounded result on four
constructed tiles.

Unlike the
[per-pair separate rounding path](#carrying-winograd-rounding-phase-in-a-result-word),
the inverse before this final
correction consumes unrounded
paired forms. Its partial
integer sums can be odd,
so the earlier even-result
binary32 guarantee cannot
be applied to those partial
sums. In the fixed raw INT4
construction the documented
range is below \(2^{24}\).
For a broader transformed
byte envelope, use sufficient
integer inverse width or
prove every partial sum
exact before claiming
binary32 equivalence. The
wire headroom and the local
inverse representation are
distinct feasibility checks.

## Placing the separately rounded pair operation

For the
[translated seam arithmetic](COMPOSITION.md#exact-separate-rounding-across-a-k-seam),
three interfaces can deliver the
same rounded inverse input.
They do not have the same
availability or recovery contract.

| Placement | State that must survive | Stage with new work |
|---|---|---|
| Round the accumulated prefix at the K boundary | Tie bit on a common step, with a larger residue if exact raw fallback is still due | MAC feedback before accepting the next segment, then a prefix-relative tie at output |
| Keep the K feedback exact and round at egress | First-segment phase until the combined sum is ready | Local residue comparisons and quotient correction before the existing return |
| Publish the unrounded pair with phase | Phase in the return and any cross-return reader state | Consumer unpacking and separate-rounding correction |

Both local rounding placements can
publish one already-rounded word.
The first changes a real recurrence:
the next segment can add to the
rounded prefix only after that
prefix has been installed.
If the old schedule leaves
\(g\) free time before the next
dependent MAC and the new
feedback result takes
\(\lambda\), the same chain
needs at least
\(\max(0,\lambda-g)\)
additional time before that MAC.
Other independent contexts can
hide some of this time only if
their storage and issue slots
are available. An abstract
K issue calendar alone cannot
measure that overlap.
Order different dyadic steps
to save tie state only if
the producer, DMA and
matrix-argument layout can
provide the new order.

The second placement leaves
this recurrence unchanged and
instead places a signed unit
quotient correction on egress.
With a common unit and
sufficient accumulator width,
the return can carry just
the corrected sum. It need
not transport old phase
fields merely to reconstruct
that one output. It does
have to finish before the
consumer's bank update.
The existing
[bank timing counterexample](#carrying-winograd-rounding-phase-in-a-result-word)
shows that a delay applied
to only the paired returns
can change the bank conflicts,
even if return bytes remain
unchanged. A reference that
may still select the raw sum
requires its residue or an
alternate exact path.
Before deciding the location
of the precision operation,
check which mode is irrevocable
at the seam and which reader
still needs the original
information. This decision
can dominate the one-bit
tie cost.

## When a delayed result can share an inverse-bank update

A deadline can be tight even when the steady-state issue and output
bandwidths suffice. Fix a warm tile issued no earlier than tick zero,
with one result issue per tick, return latency at least three ticks,
and one additive update to the bank holding its top-left corner per
tick. Each independently issued form reads at most two transformed
planes. Ordinary nearest-even phase tags may report residues modulo
the rounding period. Updating that corner requires the independently
issued values that carry its dependencies.

The top-left corner uses the nine planes with indices
\(0\le i,j\le2\). For any one of these planes there are two raw
input tiles with identical filters and a difference of exactly
\(8e_i e_j^\mathsf{T}\) in the scaled transformed product.
In the
[raw impulse basis](COMPOSITION.md#one-shared-phase-in-the-scaled-integer-f23-basis),
the one-axis unit impulses or their signed sums generate
\(2e_i\). In particular the two impulse responses with source
index 1 and filter indices 0 and 1 add to \(2e_1\). Taking a
tensor product and doubling one raw amplitude gives the desired
difference with at most four input channels. Both step-two and
step-four nearest-even rounding preserve the difference and its
phase modulo the respective period. Every form that omits that
plane is identical on the two inputs. Consequently the forms used
by the corner must cover all nine planes, even if they can use
those phase tags. At least five forms are required.

For separate bank updates, deadline seven leaves exactly five
available slots, ticks three through seven. The five contributing
issues cannot have total issue time below
\(0+1+2+3+4\). Their bank service times must sum to at least this
quantity plus five base return delays plus the sum of any
additional delays. But \(3+4+5+6+7\) already equals the lower
bound with zero added delay. Any positive effective delay on a
required return rules out deadline seven **for every issue
permutation** under separate updates. This argument also applies
to a larger graph slice whose required forms saturate a bank window.
It depends on exact dependency coverage, available issue time, and
the way results consume bank service. A local arithmetic stage only
counts as a delay if it moves result availability beyond its
previous earliest tick.

In the 13-tick paired calendar with one extra tick on the paired
forms, the vertical top term \(T\) issued at tick three and the
singleton \(P\) issued at tick four become available together at
tick seven. Their contributions to the two upper corners are
\((T,-T)\) and \((P,-P)\). Their simultaneous write requests to
each upper bank refer to the **same** corner. One lane-wise add
\(U=T+P\) can feed the two existing writes as \((U,-U)\).
The two bottom-corner updates of the singleton are still due at
tick eight and use \(P\) directly. Where the intended reference
rounds each plane separately, \(T\) and \(P\) must already equal
the corresponding rounded forms. The merger occurs in the exact
inverse accumulator domain.

The top-left corner still completes at tick seven. Other
corner completion times move from \((12,14,14)\) to
\((13,15,15)\). The start of full-tile output remains tick
26 with two live egress buffers and sixteen outgoing half-slots
per period. The opportunity requires simultaneous access to two
result vectors and a vector sum on the existing bank-update path.
The merger replaces four corner updates by two at that tick.
A second visible result, path steering and possibly a 512-byte
register must be provisioned.
Additional physical latency on that critical sum can lose the
first-corner deadline. Inexact accumulation can also change the
reference under the changed addition order.

For other graphs, conflicting requests to different addresses
cannot be serviced by this particular merger. Requests to the
same address can share an update when their operation permits
composition, deadlines allow their joint arrival and the receiver
can access and combine them in time. When the conflicting address
updates share the same sum up to a sign, they can reuse one
calculation across banks. These are schedule and arithmetic
conditions for introducing a merger, with capacity, buffering and
forwarding still part of the architecture comparison.

## A late gate can defeat an early result merger

The [projection condition](COMPOSITION.md#which-early-projections-survive-a-late-vector-gate)
distinguishes an early linear reduction from a reduction across a
still-unresolved nonlinear stage. For example, the
[archived GLUMBConv schedule](https://github.com/Vokerlee/tensor-inference-experiments/blob/1190abdedcaecd247a766b37cf9d458133f641c0/reports/2026-12-09-glu-storage-residency.md)
specifies the first projection, elementwise and depthwise
operations, then the value–gate product before the next pointwise
projection. The existing producer pairs 64 value lanes with 64 gate
lanes per N128 result. Retaining overlap in the
[halo alternative](https://github.com/Vokerlee/tensor-inference-experiments/blob/7337ddcf6f5d6f67d0bb37257907a05ed046c5c3/reports/statistics/2026-12-20-glu-halo-layout/README.md)
keeps the original pre-SiLU FP32 words, including their spatial
identities and future tap obligations. A merger at the later
value–gate cut would need the matching gate for each lane, as well
as all outstanding readers at the earlier cut.

For independent admissible changes of the gates on used lanes,
the next pointwise projection cannot justify replacing the earlier
values by their ungated sum. A late value of the gate distinguishes
histories which have that same sum. Even a tied gate does not
certify this reduction in the archived BF16 contraction contract
when moving the gate would move the BF16 conversion. The paired
route that computes the actual gated products before publishing
the contraction input is the legal existing control. The reachable
joint gate and value set with the actual checkpoint weights has not
been characterized by this comparison.

A candidate with gates shared across known groups can use their
partial projections only when its graph and numeric contract certify
the reduction. With compatible exact arithmetic, a disjoint group
partition can evaluate each ordinary projection product once, and
store its group sum instead of the original coordinates if that
sum is narrower after precision and tiling are charged. The
decoder still has to scale and combine every group sum. Count
separately their peak storage, argument traffic and issue slots for
early projections, and access to the completed sums before the
output deadline. A common reduction basis alone cannot justify
merging bank requests whose values must still be visible as distinct
inputs to the gate. This is a constraint on an architecture decision
even if all those requests have the same planned destination.

## Pricing an approximate projection before the gate

The [worst-case certificate](COMPOSITION.md#the-smallest-worst-case-error-of-an-early-gate-record)
needs a proven gate envelope when it authorizes eviction.
A gate statistic produced later can improve the decoder, but it can
authorize eviction only if both outcomes still fit the deadline or
if the earlier envelope already guarantees the chosen output.
For the scalar upper bound, precompute maximum coefficients by
receiver row group, then accumulate one absolute weighted sum per
chosen group. This avoids a new matrix product for the certificate.
Price earlier access to the values, the vector reduction and the
buffer lifetime until its result is known. A median-based decoder
also needs the relevant gate lanes visible. Its scalar error advantage
over the center bound need not justify median work for each output
row of a dense projection.

The [archived GLUMBConv geometry](https://github.com/Vokerlee/tensor-inference-experiments/blob/1190abdedcaecd247a766b37cf9d458133f641c0/reports/2026-12-09-glu-storage-residency.md)
has 2,880 gated BF16 contraction inputs and 1,152 output channels
per spatial position. A complete gated BF16 row occupies 5,760 B.
One dense FP32 projected row occupies 4,608 B, so the bare payload
saving at that boundary is at most 1,152 B if the other state is
held fixed. Two simultaneously live full-width FP32 group
projections cost 9,216 B before gates, certificates, or fallback
storage. To fit below 5,760 B in this comparison, their total
number of live FP32 coordinates must be less than 1,440.
Partial projection may instead stream or reuse output accumulators.
That changes the lifetime or service schedule and should be
evaluated against the existing spatial fusion route, which already
avoids materializing every complete gated row at once.

Splitting early omitted coordinates from late corrected coordinates
does not by itself increase the mathematical multiply count.
With fixed K packets and separate early and late issues, each
packet containing both sets must be visited twice. A retained
subset scattered through every native packet therefore duplicates
the packet visits even if its arithmetic column sets are disjoint.
A route that repacks columns and weights may avoid that charge
if packing and subsequent service fit the same calendar. The correction-plus-center route also needs
sufficient partial-output bandwidth and eventually the original
matched rounding. Thus an early certificate can change the
storage decision only if it yields enough accepted tiles at
certifiable tolerances, has service before eviction, and avoids
paying the savings back in duplicate issues or output state.
The archived case specifies the widths and an exact control.
It has not established a gate envelope or an end-to-end
model tolerance for substituting an early projection.

## What repacking would have to buy at the contraction input

Apply the
[packet gain rule](SERVICE.md#when-processing-k-packets-early-shortens-the-late-path)
to a conditional split of the archived GLUMBConv contraction
geometry. Each position has 2,880 input columns, K128 packets
and nine output panels. Suppose half of each native packet is
eligible for early approximation under a matched receiver
certificate, including 32 out of 64 valid columns in the tail.
This is a constructed placement using the archived shape.
It does not characterize the SANA checkpoint gates.

- The all-late contraction issues 23 packets per output panel,
  or 207 per spatial position under the common gate barrier.
- Keeping the native order forces 23 early issues and all 23
  late issues per panel. Even with enough free early slots,
  this opportunity cannot shorten the issue suffix.
- Repacking the 1,440 early columns and the 1,440 late columns
  separately needs 12 packets each per panel. Across nine panels
  there are 108 early and 108 late issues. The excess is nine
  issues against the baseline. If \(a\) early slots are
  available per position across the panels, the modeled gain is
  \(\min(a,108)-9-h\). It is positive only if the schedulable
  early issues pay for those nine extra padded issues and the
  unhidden suffix \(h\).

A materialized early projection uses 4,608 B per position in
FP32. The 1,440 BF16 columns it represents account for 2,880 B.
If the two phases coexist with an entirely resident late half,
the early record and late half total 7,488 B. Streaming the
late half avoids assuming that coexistence. It also incurs real
input and output scheduling obligations before the next reader.
For the archived 11-row stripe of a 32-wide map, a live early
result per position alone would reserve 1,622,016 B of RES before
other users. Pinned weights, FP32 accumulator lifetime, gate
visibility and the original receiver tolerance remain prerequisites.
This fixture identifies a break-even to compare with the existing
[spatial fusion route](https://github.com/Vokerlee/tensor-inference-experiments/blob/1190abdedcaecd247a766b37cf9d458133f641c0/reports/2026-12-09-glu-storage-residency.md).
It does not establish a free slot calendar, an actual early
eligibility map or a positive speedup for that layer.

## The resident-result ceiling of an early stripe

In the
[addressed GLUMBConv control](https://github.com/Vokerlee/tensor-inference-experiments/blob/07837861472fcceea85e79bd5d9cd8844b75d6d8/reports/statistics/2026-12-20-glu-halo-ports/README.md),
the two published address colors reserve 1,819,648 B and
1,819,904 B of the 2 MiB result arena. The reservation includes
the existing output region and the two-vector queue. Freeze
that layout and provision a disjoint additional region for
early projections. The optimistic byte budget for that region
is 277,504 B or 277,248 B, respectively, before any new
metadata or bank reservations. This is a fixed-layout comparison.
An overwrite, reuse of a region after the actual last reader,
or forwarding to a different tier changes the relevant budget.

Apply the [shared-arena cut](SERVICE.md#which-early-issues-can-share-a-result-arena)
to early projections retained through one new common gate barrier.
A panel at one position keeps 128 FP32 words, or 512 B. At most
541 such panel–position records fit the residual bytes under
either address color. They can represent at most 60 positions
with all nine panels simultaneously ready. A single panel across
an 11×32 stripe fits, whereas two complete panels would need
360,448 B. The complete stripe needs 3,168 panel–position
records if all nine projections across all 352 positions are
held across the same barrier.

In the
[repacked half-column alternative](#what-repacking-would-have-to-buy-at-the-contraction-input),
each activated panel–position can move at most 12 of its issues
to the early calendar and saves at most 11 issue slots of the
late path after its extra padded issue. If unactivated panels
can keep the ordinary packed form, the frozen additive arena
caps the possible saving at 5,951 ticks of the unit issue
resource per stripe, before the unhidden suffix. It admits at
most 6,492 early issues even with more free matrix slots.
These are upper bounds for the constructed split and a common
retirement barrier. They leave the actual first-reader and
throughput comparisons to a common addressed schedule with
overlapping lifetimes. Independent first-stripe or per-cut
feasibility checks cannot supply that schedule.

## When the final address can hold the early projection

Consider one result vector with an early projection \(p\) and
a late contribution \(q\). The certified target route publishes
\(y=\alpha p+q\), where one scalar \(\alpha\) is known before
the first late contribution is applied. The formulation concerns
the candidate's numeric contract. In particular
[the original gate-product conversion](COMPOSITION.md#a-rounded-gate-can-invalidate-the-common-scale-shortcut)
can invalidate the late scale algebra unless its error was included
in the accepted tolerance.

Suppose the result address holds a full-width accumulator and its
previous owner's last uncopied read has completed before the first
early store. Neither a final reader nor an independent raw-partial
reader observes a wrong generation. Store \(p\) at the final
address, read it as the preload of the first late update, scale the
preload exactly once, and use that update's ordinary result store.
Subsequent updates and final publication use their original
accumulator semantics with the new partial in place. The normal
one-read and one-write interface suffices for that transition
provided it allows the scale before the first late update consumes
the preload. Intermediate and final arithmetic must follow the
certified order, with adequate width. A future raw-partial reader
would require the original value or a separately certified and
priced way to reconstruct it.

An alternative scales the stored partial in a separate pass and
then rereads it for the first late issue. Per active N128 FP32
state this costs an extra 512 B read and 512 B write relative to
the fused preload. If the gate is ready at \(g\), the normal
partial read ends at \(s\), the ordinary LHS is ready at
\(\ell\), and the scale/forward operation has latency
\(\lambda\), the fused issue changes from
\(\max(s,\ell)\) to \(\max(\ell,\max(s,g)+\lambda)\)
for those fixed read and operand events. Thus only latency
within the unused readiness window can be hidden without
reordering or adding a queue. When hardware consumes the partial
at a different pipeline stage, use that stage's deadline in
this calculation and charge any latch needed while waiting.
With fixed per-address K order, the first late packet identifies
the scale operation. A dynamic order needs an equivalent marker
or persistent status so scaling happens exactly once.

For comparison, if \(p_1\) and \(p_2\) are independent early
full-width vectors and the future may apply \((\alpha_1,\alpha_2)
=(1,0)\) or \((0,1)\), a single full-width slot cannot hold
both with a fixed-width code over the full finite value domain.
The two common futures distinguish every pair of independent
vector values. A common scale, a restriction of the reachable
pairs, additional later information or a tolerated loss can
remove the second record only under the
[receiver tests](COMPOSITION.md#which-early-projections-survive-a-late-vector-gate).
Sharing an address between successive states is useful only when
the successive values do not have simultaneous independent readers.

### Ownership in the archived stripe calendar

The [addressed GLUMBConv schedule](https://github.com/Vokerlee/tensor-inference-experiments/blob/07837861472fcceea85e79bd5d9cd8844b75d6d8/scripts/glu_halo_port_calendar.py)
maps position \(r\) local to a stripe and output panel \(j\)
to 256-byte line offset \(2(9r+j)\) in the existing result
region. For an 11×32 stripe that region already holds
\(352\cdot9\cdot512=1{,}622{,}016\) B of accumulator addresses.
The baseline stores the first partial without a read and uses
one two-line partial read and one two-line write for each later
K slice. In the archived stripe order, the entire outgoing stripe
drains before the next stripe's sweep. Thus the current stripe
can own those addresses before its normal first partial write,
so long as its speculative stores are after the previous releases
and replace its own first partial stores. This removes the
[separate-region capacity ceiling](#the-resident-result-ceiling-of-an-early-stripe)
for such **within-stripe** aliases. Under the fixed mapping, the
same offsets are reused by the next stripe. Starting its partials
while the previous stripe's reads are still outstanding requires
per-address capture times, disjoint locations or separately
retained old values. An early handoff at a stripe boundary and
a longer sustained overlap are different claims.

A hypothetical preload scale could reuse the archived normal
partial traffic. A standalone extra pass on all 3,168 panel
states would add 6,336 reads and 6,336 writes in 256-byte beats.
The pass adds 12,672 bank slots of demand, requiring at least
6,336 elapsed ticks of two ideal RES banks if considered
alone. This does not say how much falls on the critical path. The archived replay budgets two outstanding returns and
the usual RES reads/writes. It does not expose a scale on the
accumulator preload, a released-resource window for the proposed
early GEMMs, or permission to expose partial values to final
readers. The comparison therefore identifies both the address
reuse opportunity and the datapath operation a candidate must
supply or schedule separately.

## Which accumulator transformation belongs on which path

The
[scale relocation](COMPOSITION.md#moving-a-common-accumulator-scale-to-the-output)
gives a compiler alternative to an
[in-place scaled preload](#when-the-final-address-can-hold-the-early-projection).
This alternative uses the same accumulator slot and transforms
the late contraction operands instead. Apply the compensating
scale on the last existing output store or a next-reader route
that already accepts the same wider representation and service.
It pays no extra result pass only when the operand preparation
and the outgoing transform can share their existing routes.
A common scale known by the late issue can be metadata if that
operand's encoding actually supports an exponent change without
changing its numerical values beyond the certified limits.
A separately materialized late operand or an extra wide output
transfer must be priced. A scale shared across an output row
but varying between positions is naturally applied to LHS
operands or their context, not to one common programmed RHS
unless the schedule licenses per-position RHS changes.

A commodity control already supports conversion on a result
read. The
[pinned Gemmini specification](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#memory-addressing-scheme)
exposes scaled-down input-width reads and unscaled full-width
reads, alongside overwrite or accumulate writes. A scaled
narrow output can suffice when the target output is already
narrow at that point. The documented unscaled wide mode and
narrow scaling mode by themselves offer no guarantee of a
transformed wide preload within a dependent issue's interval.
The existing wide read, vector transform and ordinary
overwrite/reload remain the comparison route. Move a transform
to a different read or format only when all receiver references,
including exact fallback, still hold.

For the paired Winograd tile the required arithmetic differs.
An accumulator prefix that must be rounded and reused inside
the K issue is consumed by the next dependent MAC before the
finished pair can be read on egress. A transformer attached
only to completed results cannot modify that recurrence
while preserving the same issue. The
[egress residue route](COMPOSITION.md#exact-separate-rounding-across-a-k-seam)
instead leaves the recurrence exact, saves the first raw
segment residue and corrects the final quotient by \(-1,0,+1\).
A unary scale or round of the total does not have that residue.
For example at step four, raw segments \((1,5)\) and \((3,3)\)
have the same total six and separately rounded sums four and
eight. The final low-bit prefix tap, quotient correction and
deadline therefore remain part of the egress proposal. A separate
plane route can avoid that tap, but the
[ordinary and paired issue budgets](#preparing-paired-operands-without-a-full-transform-each-tile)
then have different matrix and input-link service.

| Candidate placement | Sufficient for the relocated late scale when | Sufficient for separately rounded paired Winograd when |
|---|---|---|
| One existing output conversion | The rescaled late operands and output format satisfy the common-scale proof, and conversion fits the reader window | It can access the first-segment residue and apply the bounded correction before the existing return |
| Transform on external partial reload | The common scale is ready before the preload deadline or has a legal wait | The K seam already exposes the partial to this reload and the translated tie state is available later |
| Transform on local K feedback | The early projection crosses this same feedback seam, or is explicitly routed there | The rounded prefix reaches the next MAC in time and the appropriate phase survives |
| Separate vector pass | Required read, modify and write events fit at the same accuracy and deadlines | The interface exposes the segment values in time without consuming the savings in extra commands or transfers |

One arithmetic block may share dyadic scaling, low-bit
comparisons and quotient adjustment across modes if its source
and destination paths provide the required operands within those
windows. A shared operation on paper does not remove a tap on
an internal state. In the archived 13-tick paired calendar, even
one effective tick of delay on a required result loses the first
corner if all updates remain separate.
The [coalesced-corner route](#when-a-delayed-result-can-share-an-inverse-bank-update)
restores that deadline only when both vectors and a shared
addition are visible at the original bank-update tick. This
makes availability and arbitration part of the hardware choice
even in the case where both transforms can end at egress.

## The service cost of an exponent-only operand view

The [MX exponent redistribution test](FORMAT.md#redistributing-a-dyadic-scale-across-fixed-mx-payloads)
can replace a scaled preload without rebuilding FP8 element
codes, but only if both numeric views are supported by the
physical operand paths. Compare three routes on the same
low-precision reference and accumulator schedule.

- **Activation-only adjustment.** Keep the programmed RHS
  image and compute the new activation exponents from the
  row shift. This can act on the normal read of the scale
  plane. A producer-owned copy or immutable view is needed
  if another reader still expects the original exponent.
  A round trip through a rewritten exponent buffer is a
  different route.
- **Redistributed adjustment.** Offset the activation scales
  and compensate in the RHS image. Static compatible offsets
  can reuse prepared contexts. Selecting a different image of
  the exponents introduces weight-side timing and storage
  obligations under the
  [cold context condition](#cold-starts-and-the-cost-of-changing-weight-contexts).
  The sharing interval can be empty, requiring repacking the
  row cohort, giving up that relocation or using an original
  wide route.
- **Scaled preload or vector pass.** Leave activation and
  weight codes and metadata on their ordinary routes. A
  supported accumulator transform or charged wide read and
  write can handle the remaining admitted scales. Its costs
  are the existing [preload and ownership comparison](#when-the-final-address-can-hold-the-early-projection).

On the example K256 operand path, 256 FP8 codes occupy 256 B and
eight separate E8M0 scales occupy eight more bytes before
alignment. If all those bytes share a fixed 256 B/tick port
and nothing else consumes it, 32 consecutive issues still
require at least 33 port ticks of traffic. This bound is for
sustained traffic, even if a finite initial latch hides the
shortfall on one issue. Local production or a separate scale
path able to supply eight scale bytes per issue can avoid that
particular payload-port bound. A constant row offset can be
carried once as context and incorporated into the exponent
read; it does not eliminate the need for the original per-block
exponent data. Buffered reads, burst granularity and other
readers can add service beyond these byte counts. MX defines
the numerical block, not how the implementation moves its
metadata.

The byte result concerns a K256 FP8 candidate under the declared
link rates. It does not substitute that format into the
existing BF16 GLUMBConv schedule or establish output accuracy
on that graph. First establish a common quantized reference and
check raw or higher-precision fallback. Compare a locally
adjusted view against the
[late-scale preload](#when-the-final-address-can-hold-the-early-projection)
with the same numeric domain, gate availability, issue slots
and output deadlines. If the epoch that owns the existing
metadata has no safe view at the issue time, arithmetic equality
alone cannot authorize the cheaper route.

## A row correction instead of replicated MX contexts

The [combined-exponent construction](FORMAT.md#correcting-the-combined-block-dot-exponent)
provides a candidate datapath capability for the case where
the compiler cannot assign one weight exponent image to all
early-scale views. An existing reference for joining microscale
products and the previous accumulator is
[MXDOTP](../../literature/papers/2025-islamoglu-mxdotp.md).
Its operation streams both ordinary scale factors and adds the
shifted accumulator in fixed point before converting to FP32
[as described in Section III](https://arxiv.org/html/2505.13159v1#S3).
The candidate here is an independently selected row correction
at that pre-conversion scale calculation, or an equivalent
virtual activation exponent carried to the same point.
The streaming reference makes the scale staging cost explicit.
It supplies neither array timing for K256 nor a comparison
against the previously derived common-offset constraint.

For K256 with MXFP8, keep the 256 code bytes and eight original
scale bytes per issued LHS vector. One uniform row correction
in the declared range fits an additional signed byte if carried
with each issue. Alternatively, eight virtual activation
exponents of nine bits pack into nine bytes, again adding one
byte over the original scale plane before alignment. The former
can reuse a stable context value and avoid reading the byte on
every issue. The latter can precompute subtraction at ingress
and leave the result path to sum the widened exponents. Both
need sufficient metadata service and the widened combined
range. If every issue carries 265 total LHS bytes over the
same 256 B/tick path, the sustained lower bound is 265 ticks
per 256 issues before further reservations. A separate path
or a pre-existing correction field changes that comparison.

Set the correction's deadline at the first state update that
must consume the adjusted block scale. If an unscaled mantissa
sum can wait with its original metadata, the correction need
not arrive before raw dot execution. The waiting record must
then be held until the corrected exponent, the dot and the
accumulator are jointly available. A bound on the number of
overlapping waiting records follows from the same
[shared-arena cut](SERVICE.md#which-early-issues-can-share-a-result-arena)
when the waiting lifetimes and service windows are fixed.
If the uncorrected scaled result is already irreversibly
rounded, waiting for the correction at that point can be wrong.

Use the [prepared-context alternatives](#the-service-cost-of-an-exponent-only-operand-view)
as a control. When one ordinary offset already fits all the
active rows, the internal correction must win on some other
resource to justify its arithmetic and service. When prepared
views would split a shared RHS cohort or require reprogramming,
a single retained image plus timely row corrections can avoid
that split. It still cannot admit a late exact fallback unless
the unmodified inputs, block record or another sufficient
observation remains available. The arithmetic comparison
therefore identifies a precise regime for examining the
new path without claiming a positive physical timing result.

## When a local exponent correction beats context programming

Use the [optimal ordered-context comparison](SERVICE.md#choosing-context-boundaries-with-ordered-deadlines)
with equivalent numeric views. In the MX example, the
[exponent offset intervals](FORMAT.md#redistributing-a-dyadic-scale-across-fixed-mx-payloads)
can realize the demanded subsets \(\{0\},\{0,1\},\{1\}\) of a
prepared context menu. With a fixed weight exponent zero,
activation exponents 127, 0 and −127 and shifts 0, 0 and 1
give those three subsets. Dyadic element values can keep the
products finite. Under the sparse releases \((0,10,11)\) with
serial setup five, both a correction with no added service and
the strongest prepared route can finish at tick 12. Under dense
releases \((0,1,2)\), a common image with a
[block correction](#a-row-correction-instead-of-replicated-mx-contexts)
can finish at tick three if its metadata and arithmetic do
not increase service. The best ordered prepared route finishes
at eight. The correction may therefore spend up to four full
ticks of additional unhidden service and still improve the
final integer deadline in that dense fixture. Earlier row
deadlines can make the admissible overhead smaller. Altering
the row order or allowing independently ready weight images
changes the relevant control.

The same serial obstruction applies without MX. The
[paired Winograd first-corner bound](#when-a-delayed-result-can-share-an-inverse-bank-update)
requires the five contributing forms to take the first five
issue slots to meet tick seven with separate inverse writes.
If those forms have distinct RHS contexts and a serial context
transition occupies even one issue slot, their earliest
issue window is no longer sufficient. The published calendar
takes the relevant weights as ready. Holding them in local
memory without selection readiness does not implement that
control. An MX exponent correction cannot account for
transitions between genuinely different Winograd weight codes.
Preparing the image while an independent issue is running,
supporting simultaneous ready views, or compiling a different
form and consumer route can change the result. Hence the same
time obstruction identifies different physical remedies
depending on which parts of the context actually change.

## When early information replaces ready weight views

The
[timed preparation recurrence](SERVICE.md#preparing-late-choice-contexts-to-different-depths)
distinguishes a small catalogue of weights from a feasible
set of prepared views under heterogeneous reader deadlines.
For the scalar MX example, the intervals \([l,u]\) can be
realized without changing the original weight exponent zero.
In a two-row cohort set activation exponents to −127 and 127
and row shifts to \(l\) and \(u\) respectively. The
[shared exponent bounds](FORMAT.md#redistributing-a-dyadic-scale-across-fixed-mx-payloads)
require the common offset to be at least \(l\) for the first
row and at most \(u\) for the second. Finite codes for 16
and \(1/8\) in the two rows can keep the relevant decoded
values representable for the example offsets 1 through 3.
Holding preselected context prefixes is therefore an exact
control, conditional on the context view actually being
restartable and separately banked or staged.

For a concrete temporal comparison, let the full setup take
six units and the four possible receiver histories be the
two depth-five intervals and the two depth-two singletons.
One unit of post-reveal service remains for either tight
history, four for either relaxed one. If nine preparation
units and two slots are available, no shared early staging
plan can meet all deadlines. A third slot suffices. So does
one timely bit that distinguishes the histories with intervals
\([1,2]\) or \([1,1]\) from those with intervals
\([2,3]\) or \([3,3]\): prepare only offset 1 or only
offset 3 respectively, at depth five. That bit must arrive
with five service units still free before reveal. The same
bit after the preparatory window cannot recover that route.

A [row correction](#a-row-correction-instead-of-replicated-mx-contexts)
also avoids the extra prepared views when it produces the
needed scale before irreversible conversion and all affected
updates still meet the tight deadline. Test it against the
information and extra-slot alternatives on the same calendar.
A device whose contexts can only be programmed destructively
must instead use the
[serial late-choice comparison](SERVICE.md#choosing-context-boundaries-with-ordered-deadlines).
The archived paired Winograd schedule, for example, needs
particular transformed weight codes already visible in its
early issue window. An exponent correction does not generate
those codes. Earlier knowledge of the demanded form or
separately ready weights can change that service constraint.
This is a common choice-and-preparation problem with
different admissible implementations, conditional on the
real context and reader contracts.

## The context choice must arrive before useful setup

The [MX extrema and observation bound](FORMAT.md#observing-enough-mx-exponents-to-choose-an-early-context)
separates the descriptor width from the cost of obtaining it.
A producer already reading all exponents could accumulate
minimum and maximum signed adjusted exponents for its sharing
component. In the declared full range each difference needs
nine signed bits. With a common late shift, accumulate the
unshifted extrema and apply the shift to both endpoints once
it is known. When prior bounds on the unread blocks are
available, the interval certificate can succeed before the
last read. The constructed witness gives a case where none
of the unread fields can be dismissed by the corresponding
single-context guarantee. A count of eight MX scale fields for
one K256 vector is not a count of physical reads. Packing and
agreed read granularity can expose several fields at once. The
witness applies to eight groups from paired activation scale
sets only if the selected context actually binds all eight
groups to one offset and the probes expose them separately.

Consider the
[one-slot, five-unit preparation control](#when-early-information-replaces-ready-weight-views).
A choice bit observed after fewer than five free preparation
units remain cannot justify that control. If simultaneous
metadata and setup use a shared service path, first reserve
the actual metadata reads and the reduction that publishes the
certificate. Count the remaining setup slots after that event.
An ordinary metadata read at issue time may be adequate for the
[combined exponent correction](#a-row-correction-instead-of-replicated-mx-contexts)
and too late to select a prepared context. The same field can
therefore enable one lowering while failing to enable the other.
Conversely a certified producer aggregate or an existing earlier
read window can avoid extra traffic and restore the compiler route.
The substitution requires timely availability of the raw or higher
precision fallback if its ordinary route is still owed elsewhere.

For a real crossover comparison, preserve the native first
and sustained reader deadlines and fix legal side-path widths,
bank masks and metadata release times. Charge the worst-case
field cover when a guarantee is required and an explicit
conditional acceptance rate when the route may decline.
Neither an unobserved one-bit choice nor an assumed single read
for many scale fields provides those facts. The evidence here
identifies the necessary observation and timing condition.
It does not establish that the specific archived BF16 graph
publishes such an MX certificate.

## Archive screen for the ordinary MX context

The [archived GLUMBConv case](https://github.com/Vokerlee/tensor-inference-experiments/blob/d080ff93b7e7dc93ec9bc9808cf74056c3327ed1/reports/statistics/2026-12-09-glu-storage-residency/README.md)
contains audited INT8 codes and per-64-channel dyadic steps.
Split each parent group into two 32-channel groups.
For maximum absolute code \(q\) and step \(2^e\), the parent
codec and its no-saturation bound enclose the original
maximum magnitude in that half in
\[
  [2^e\max(0,q-1/2),\ 2^e\min(127,q+1/2)].
\]
Evaluate both ends with the declared conservative E4M3
covering rule \(a=\max(-127,\lceil\log_2(M/448)\rceil)\)
for nonzero \(M\).

In the [hosted archive screen](https://github.com/Vokerlee/tensor-inference-experiments/blob/a2007b24059203261292d8ecc74f1d514d962d3e/reports/statistics/2026-12-21-mx-archive-headroom/README.md), over 56 sets,
896 rows and 80,640 groups, every
possible exponent under these envelopes lies in \([-14,-4]\).
Of the individual groups, 2,465 have an uncertain exact
covering exponent. The E8M0 margin of the whole conservative
envelope with \(c=0\) nevertheless admits every compensating
shift from \(-131\) through 113 at the field level, so all
rows pass the predefined ±16, ±32 and ±64 checks. No change
of RHS exponent image is needed to accommodate those tested
shifts on these operands. This rules out the **input exponent
field limit** as a justification for a special combined-exponent
path in this case.

The hypothetical shifts are a stress range, not observed gate
values. This calculation accounts for reconstruction uncertainty
from the older INT8 codec but does not execute E4M3 on the
graph. Quantized receiver accuracy, product range, the way
the scale is generated and delivered, and the correctness
of moving a gate past a rounding boundary remain separate
requirements. The [prepared-context obstruction](#a-row-correction-instead-of-replicated-mx-contexts)
is still a valid full-range result. Reopen this application
only if a justified scale or a different valid capture makes
the common-offset bound active, or if an independently priced
metadata path gives a gain even far from the exponent limits.

## Which resources an empty K packet can release

The [numeric zero condition](FORMAT.md#when-rounding-creates-an-empty-matrix-packet)
makes packet-level skipping depend on which zero codes
coincide within the existing issue layout. The
[receiver budget](COMPOSITION.md#certifying-a-packet-mask-before-selecting-the-scale)
tests the alternative of selecting such packets explicitly
and then choosing the scale of the surviving data. This
builds on the distinction between gating, skipping and reuse
in [Sparseloop](../../literature/papers/2022-wu-sparseloop.md)
and on structured zero tags in
[SPOTS](../../literature/papers/2022-soltaniyeh-spots.md).
Neither runtime zero detection nor the coexistence of sparsity
and a systolic array by itself distinguishes the proposal.

Fix a contraction that reuses the weights of each K packet
across a batch of positions, and repeats this across \(N\)
output panels. Let \(m_{rk}=1\) if position \(r\) has an
active packet in context \(k\), and zero if the complete
packet can be omitted. Suppose there is one issue per active
position and context on each panel, and weights for a context
are prepared once per panel per batch. With a skip tag
available in time, issue demand is
\(N\sum_{r,k}m_{rk}\). Required weight context loads are
\(N\sum_k[\sum_r m_{rk}>0]\). A context with any remaining
position still needs its weights. For two positions and two
contexts, an active diagonal and a single active column both
use two issues per panel. The diagonal needs both context
loads, while the column needs one. Thus neither element zeros
nor the number of skipped issues determines the weight-side
saving.

The timed route must have the skip tag before the associated
payload read or issue if that event is to be removed. A tag
learned at the multiplier may save switching without changing
the read or issue calendar. If the weight context or future
input is already prefetched, count the corresponding traffic
as paid. An omitted first issue requires the next real update
to use the original initial state. An omitted last issue
still needs publication of the appropriate accumulator state
by the receiver deadline. With no remaining issues the bias,
prior update or defined zero can still need delivery. A zero
increment can be suppressed only under the intended finite
numeric semantics, including any observable zero signs or
exception conditions.

For im2col, existing padding and boundary windows are static
skip candidates, separate from runtime numerical masks. For
Winograd, zeroing a transformed packet changes the later
inverse and other readers, so the certificate must cover
those responses. Both mappings use the issue and weight-load
counts only after fixing legal layouts, metadata availability
and accumulator ownership. They can trade an apparent issue
saving for a larger staging or repacking cost.

## Whole-packet masks on the archived ConvNeXt projection

Use the [packet-mask conditions](#which-resources-an-empty-k-packet-can-release)
on the frozen ConvNeXt V2 GRN/FC2 cut. Compare the union of
whole K128 masks with precision-only actions while keeping
the original RHS groups of 256 and 128 columns. The
previously checked decoded-real projection is the local
reference. For INT8, the exact control enumerates the
covering dyadic step and all coarser steps up to the
all-zero representative. The mask is applied before
choosing the scale of the retained values. This makes the
test sensitive to an advantage from coordinating the two
operations rather than reducing a favorable isolated packet
at a fixed scale.

In the [hosted replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/7e9beaff1b809013638f688025bb7ee7a414e4a3/reports/statistics/2026-12-21-grn-packet-masks/README.md), over 36 archived
rows, the best precision-only and joint
routes both need 80, 94 and 108 issues at relative output
L2 tolerances 1/64, 1/128 and 1/256, respectively. All
retain 18 logical prepared RHS groups across the nine
cohorts. At each tolerance no row gets an additional saved
issue from an exact joint choice. The smallest relative
output error among nonempty explicit K128 masks is about
15.45% even when all admitted retained quantization choices
are available. This makes lack of a good omission detector
irrelevant to the rejection of these masks on the archive.

There is nonetheless an opportunity to study precision
admission. The best common retrospective action per layer
needs 96 issues at the 1/64 tolerance, compared with 80
for row-dependent precision. The tested causal interval
certificate still needs 108, even when its error upper
bound is given the exact reference magnitude. Thus the
gap between certifiable and exact precision savings
cannot be diagnosed as a small reference denominator alone.
The next unresolved question is whether a small observation
that preserves the relevant directional relation between
the input and its quantization residual closes that gap
without computing the projection twice.

The archive is one captured image and three layer fragments.
The conclusion concerns this fixed packet layout, local
output error and exact-real reduction from the archived
operands and weights. Whole-network quality, changed K
layouts, partial-lane work or measured hardware time require
separate evidence.

## What a joint moment certificate can buy before issue

The [relative Gram test](COMPOSITION.md#exact-relative-error-test-from-a-joint-source-gram-matrix)
distinguishes the correlation captured by cheap scalar
moments from the missing orientation relative to the next
matrix. Under its full orientation relaxation, a receiver
with a nontrivial kernel can defeat even a very small
noncollinear source error when the reference projection is
poorly determined. In the archived GRN/FC2 cut the matrix
has 384 input and 96 output coordinates. Its full-input
kernel exists by size alone. For an unbiased receiver, the
three scalar moments alone generally cannot certify a
noncollinear pair on that model. The actual archive includes
a prepared offset. Its aligned and orthogonal contributions
must be handled explicitly before using this rejection test.

An existing wide prefix or a small number of fixed directional
observations can constrain the missing orientation. A certified
right singular direction needs two scalar reductions over an
activation and its residual, unless one of them is already
known from an original data path. These reductions can run
alongside values that the quantizer already sees. They need
weight-side coefficients, accumulation width, and availability
before the remaining issue. They do not require emitting all
96 output coordinates. If coefficients are approximated or
the observed subspace is only approximately invariant, charge
cross terms and arithmetic errors before using the test.
Directions that become visible only after the precision choice
can price a later safeguard but cannot authorize the earlier
issue.

The
[archived precision opportunity](#whole-packet-masks-on-the-archived-convnext-projection)
gives an exact retrospective upper control and an existing
interval certificate with no accepted issue savings. This
motivates verifying whether one or a few directions can
certify any of that gap at the same local tolerance.
A spectral formula alone supplies no acceptance counts and no
timing gain. The matched comparison should price a fixed
precision policy, a norm-only control, shared source moments
and the additional directional reductions. If the certificate
never accepts before its issue deadline, the optimization is
insufficient regardless of its later diagnostic accuracy.

## Pricing an available direction in the precision controller

An activation producer can sometimes emit a group sum, a
signed sum with fixed signs, or another linear observation
before the receiving GEMM. Such a direction need not lie
in an invariant subspace of the receiver. The
[cross-term test](COMPOSITION.md#accounting-for-cross-terms-of-an-observed-source-subspace)
allows a fixed orthogonal basis for those observed directions
and identifies the missing coupling through small prepared
matrices. In the archived GRN/FC2 contract the offset is a
prepared constant, so its coupling to the observed and
unobserved parts may be included in the offline parameters.
It does not require the two bias-shift dot products of the
equivalent source-shift formulation. A runtime residual from
another branch has a different availability contract.

For disjoint fixed signed sums of length 64, scaling each
by \(1/8\) gives orthonormal directions with dyadic
coefficients. The source and residual each need the signed
sum on the selected groups, and the Gram summary needs their
norms and cross product. The coefficients and coupling
matrices do not require new reads of the full weights per row.
However the residual sum cannot finish before the candidate
scale and rounded values exist. If the existing quantizer
first scans for a scale and then reads the block, the
certificate is ready only after the resulting reductions.
Charge any extra lookahead or activation lifetime relative to
the baseline, including exact fallback before freeing the
source.

This route targets the remaining
[precision-only gain](#whole-packet-masks-on-the-archived-convnext-projection).
First compare a norm-only receiver bound, a group-sum bound
without the cross terms as an explicitly unsafe diagnostic,
and the signed joint bound with the static coupling included.
If the valid certificate fails even with exact observations
and free preparation, native implementation of those sums
cannot recover the observed issue gap. If it accepts some
choices, retest with certified finite statistics, original
deadlines and the actual costs of obtaining the signed sums.

## Archive rejection of fixed signed group observations

On the frozen ConvNeXt GRN/FC2 cut, compare scalar source
moments with six ordinary sums and six fixed signed sums
on disjoint 64-channel groups. For the signed basis, choose
each group's weight row by maximum static squared norm in
that group, then use its signs. The observer knows both
source and residual sums. Apply the
[cross-support bound](COMPOSITION.md#accounting-for-cross-terms-of-an-observed-source-subspace)
with the fixed prepared affine offset. The calculation
encloses the complementary maximum eigenvalue by both the
trace and the absolute row sums of the complementary
output Gram matrix. All statistics are exact on the
reference grid, with outward square-root enclosures.

In the [hosted replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-21-grn-signed-directions/README.md), all three observers
certify 108 issues at each tested
relative tolerance, versus the exact precision controls
of 80, 94 and 108 at 1/64, 1/128 and 1/256. Giving the
numerator test the exact reference norm does not help.
At 1/64 the exact comparison admits 49 issue-saving
row-and-action pairs, with 25 at 1/128. In each pair, the
known output residual energy plus the complementary energy
times a Rayleigh-quotient **lower** bound already exceeds
the true error budget for all three observers. Indeed the
unobserved residual in the numerator-only relaxation can
align with that high-gain direction, and a choice of sign
makes its cross term nonnegative. Better spectral upper
bounds alone cannot repair that particular relaxation.

This result rules out the tested summaries as a guaranteed
selector for this archived issue frontier. It does not show
that the adverse direction is reachable by the actual
quantizer after all source constraints, or that more
informative observations cannot help. In particular a
joint observation that also constrains the numerator's
reachable complement could change the decision.
The next structural question is how much a small
directional subspace can accomplish even when its orientation
is chosen optimally, before testing more ad hoc sums.

## A rank screen for common precision observations

The
[optimal zero-observation compression](COMPOSITION.md#best-common-observation-dimension-for-relative-accuracy)
separates the limitation of a particular set of sums from the
limitation of their information class. If the receiver
\(W\) has rank \(p>0\), its Gram operator has
\(n-p\) zero directions. When \(r<\min(p,n-p)\),
every common rank-\(r\) observation leaves a zero reference
direction and a positive error-gain direction in its unseen
compression. The optimum worst relative test is strictly
positive for feasible noncollinear pairs on the
zero-observation fiber in the rotational relaxation.
When \(p\le n/2\), this condition applies for every
\(r<p\). At \(r=p\), observing the whole row space
exposes both receiver outputs, but forming those coordinates
may already cost the projection the controller was meant
to avoid.

The archived ConvNeXt cut has 384 inputs and 96 outputs.
For an unbiased receiver or an adjusted reference satisfying
the zero-observation hypotheses, the screen applies to any
common observation smaller than its matrix rank, assuming
the relaxed orientations are admitted. It cannot certify
the same obstruction on all archived rows. Their observed
projections and prepared offset need not vanish, and
quantization ties the attainable residual to the actual
source. The [archive screen](#archive-rejection-of-fixed-signed-group-observations)
instead checked concrete nonzero observations and an exact
reference control. Together these results set two distinct
tests for the next controller: prove a restricted reachable
residual domain, or obtain different information about
reference and error. Paying for a few extra largest singular
directions is not a general answer to relative error.

## A grouped-moment path at a normalization boundary

The [grouped-moment identity](COMPOSITION.md#deferring-block-scales-through-normalization-moments)
allows native-width integer codes to remain in result memory
until the normalization output stage. Instead of shifting
every lane before statistics, a streaming reducer can collect
one first and second moment per block, align the summaries
once per block, compute the common denominator and then use
the result on the original blocks. The second pass still
needs the codes in their original order, their block scales
and the consumer writes. If the denominator arrives after
a code version would otherwise be freed, charge the original
slot or its copy. A second reader of the unnormalized
activation must continue to see the original value or a
certified reconstruction. The normalizer's ability to absorb
a common scale does not license removing that side path.

For the declared 4,096-lane INT8 case with 32-lane blocks,
the first pass covers 128 block records. A reducer that
combines moments as soon as their scale is known need not
store 128 expanded activation blocks. It still performs
all local squares and sums. A hardware comparison should
charge the wider summary accumulator, exact exponent
alignment, denominator input availability and the second
read/pass. If the reference already fuses scale conversion
with both stages while keeping just one narrow resident
buffer, freeing an expanded tensor supplies no independent
capacity gain. In particular the
[FQ-ViT shift-and-reduce control](../../literature/papers/2022-lin-fq-vit.md)
is a closer comparator than an implementation that
materializes widened lanes by default.

When moments are truncated to meet storage or service
limits, RMSNorm can use a nonnegative omitted-energy bound.
A LayerNorm route also needs a mean and centered-variance
certificate, as the
[separate relative contributions](COMPOSITION.md#separate-allowances-for-mean-and-variance)
show. A late small-variance detection cannot recover earlier
discarded group summaries unless an original code path
remains available in time. A variant with retained narrow
codes may recover moments by reread; price every such pass.
These requirements distinguish a feasible integer route
from an algebraic cancellation of scales.

## Price the exponent anchor before narrowing moment registers

The [bounded anchor recurrence](FORMAT.md#bounded-moment-state-with-a-growing-exponent-anchor)
provides a one-pass first-stage reduction when only the
current maximum scale is known. Its width counter changes
on a block's discarded bits and on an anchor increase.
Contrast three routes:

- Read the final exponent anchor ahead of the codes and
  accumulate on a fixed grid. This removes the rebase term
  but can introduce an early metadata read or a wait before
  the first contributing block.
- Stream the anchor with the two bounded moments and
  certify the result by their final intervals. This saves
  expanded lane storage only relative to a control that
  would actually materialize it. An already fused integer
  normalizer can keep narrow codes too.
- Accumulate exact aligned moments from the known exponent
  spread, or retain local summaries and combine them
  exactly once the final anchor is visible. This pays the
  actual exact width or summary lifetime and removes the
  need to recover from an ambiguous interval.

The proposed RMSNorm path requires just the positive
second-moment interval. For LayerNorm the mean and
variance enclosures of the
[streamed certificate](COMPOSITION.md#certifying-normalization-from-streamed-moment-intervals)
need their own budget, and the final variance subtraction
may still need a wide scalar datapath. The example
fraction widths narrow the running registers but can
increase total state at modest exponent spread once both
width counters are included. Before choosing it, compare
the tested fraction widths, exponent metadata timing,
second-pass reader and exact layout. If certification
fails after the first pass, permit recomputation only if
the original codes or sufficient local summaries are still
present and their reads meet the same output deadline.

## Compare origin delivery with raw moment width

The [centering example](COMPOSITION.md#a-causal-centering-origin-can-recover-a-variance-floor)
separates a provably useful coordinate change at a
vector node from its implementation. Check the row
class and lattice first. If the origin is a native lane
of the first block, decide whether it arrives before the
remaining lanes in that block are reduced. A first
vector delivered together may need extraction and
broadcast in its critical path. A compiler-known origin
removes that dependency only for the corresponding
admitted class. If runtime admission can fail after
codes have crossed the cut, retain a path to the exact
moments with adequate lifetimes and read slots.

Then price a per-lane subtract and a block-rate
correction as separate implementations. The latter can
reuse the sums but still needs wide block scratch and
correction arithmetic. The first path can make the
reduction narrow provided alignment, lane issue rate
and second-pass reconstruction all fit. Restore an
absolute-value sibling only when its required
correction or original representation remains live.
The analytic 38 versus 44 bits are a register
comparison. A gain in occupancy or cycles requires
the entire scheduled path to fit a resource boundary
that the raw route exceeds.

## Price a common correction for normalization and matrix readers

The [reader construction](COMPOSITION.md#shared-translation-state-at-a-mixed-reader-cut)
gives an executable comparison. A compiler can build
the joint normalization components, form each matrix
reader's component-summed coefficients, and choose
between retaining literal origins, retaining a compact
common correction, and computing absolute operands for
the sensitive reader. If an origin is dropped, the
common correction must be formed while its inputs are
live and arrive before the first reader that needs it.
Charge its reduction, output broadcast, storage until
the last dependent reader, and reconstruction before
the required rounding boundary. A basis of rows can
minimize the number of linear statistics while doing
more work at each receiver than carrying its direct
correction. The
[finite-width bound](FORMAT.md#finite-correction-bits-depend-on-the-receiver-image)
can also rule out a storage gain for that basis.

For a convolution, compute the component sums after
the actual gather and padding map. A row with
coefficients \((1,-2,1)\) on a single component ignores
its origin on interior windows. With one literal zero
at a padded endpoint the same row has coefficient sum
\(-1\) over the remaining represented lanes. It
needs that component's origin unless the downstream
contract removes the border distinction. This conclusion
applies to any mathematically equivalent lowering up
to the declared finite boundaries. Changing from
im2col to Winograd can change the price and point of
correction, with the same represented border obligation
under exact arithmetic. Include border windows in any
decision to no longer carry absolute activation values.

## Early correction service can remove a register boundary

In the [staggered correction example](SERVICE.md#the-remaining-reader-response-determines-live-correction-state),
an architecture with a nine-bit correction record can
meet the exact contract if the early reader uses a legal
publication slot and the addition at the second arrival
fits the admission stage. It fails on the order with
an arrival before either publication, regardless of how
its nine bits are encoded. These are cuts between
separate events. Fusing publication into arrival, writing
to a readable external buffer, or delaying the second
arrival so that the early reader gets its slot changes
the cut and needs a new service comparison.

For example, declare abstract slots 0 through 3, with
\(a\) supplied in slot 0, \(b\) in slot 2, and both
readers due by the end of slot 3. Reserve slot 2 for
arrival, with neither reader able to publish there.
Suppose slot 1 is
available on the early reader's output path in one
configuration. Use it for \(a\) and serve \(a+b\) in
slot 3. In a second configuration the early path is
blocked in slot 1 by required work and can serve
\(a\) in slot 3. With independent reader paths in
slot 3, or two ordered publication subslots there,
both still meet the declared deadlines if sixteen bits
survive the earlier arrival. The comparison prices the
early path reservation versus a seven-bit difference
in the information needed at the constrained cut. It
does not assign a physical latency or account for
intermediate adder wires as register bits. If an
existing schedule can release the early response at
the same memory cost, require that schedule as the
static control before proposing a new port.

## Compare shift correction with the SDXL shortcut control

At the existing 512-channel, 32-group, 32-by-32
interior shortcut cut, compare a shared centered
source with local pointwise recovery or an early
shortcut followed by in-place normalization. The
[banked schedule archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-banked-reconstruction/README.md)
charges the strongest static comparator, operand bank
service and the GroupNorm2 fence. This release point
is still required. The
[raw-source identity](COMPOSITION.md#convolution-origin-correction-respects-padding-and-nonlinear-boundaries)
can instead keep the main branch in centered
coordinates and form a shortcut correction once for
each origin set and output panel. If there are \(N\)
output channels, a dense direct correction uses
\(32N\) scalar products, followed by up to \(1024N\)
scalar additions where the spatial shortcut outputs
are completed. This is separate from the shortcut
contraction on the residual. As a comparator, restoring
absolute lanes at a pointwise shortcut input uses up
to \(1024\cdot512\) lane additions before operand
delivery. Scheduling and physical rates, rather than
these operation counts, decide which route is cheaper.
The literal raw lane representation needs neither
correction and can win if the residual uses the same
issued format and storage.

A precomputed *coefficient sum* is independent of
the model input, while the correction value is not.
If a runtime correction is ready to fold into the
existing bias at the exact accumulation boundary,
a separate per-output addition may be avoidable.
Generating the corrected bias, making it visible to
every panel and retaining it until the last applicable
shortcut reader are still required. If the origination
stage is late, use the
[remaining-reader cut](SERVICE.md#the-remaining-reader-response-determines-live-correction-state)
to account for whether literal origins, pending
corrections or a fallback remain live past the fence.
This comparison does not imply a legal BF16 or
FP32 reassociation. The
[existing arithmetic replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-normalization-state-words/README.md)
detects changed words on altered normalization
boundaries. It supplies no finite equivalence evidence
for the new centered contraction. Establish exact
accumulation with a common final cast or bound the new
rounding error before assigning this path a slot
advantage.

## Distinguish frame admission from residual computation

The [dyadic admission test](FORMAT.md#exact-dyadic-residual-coding-before-irreversible-publication)
can narrow traffic at a producer cut only if its
observations arrive before irreversible code issue.
A compiler-proved exponent bin can use a fixed
frame without an additional scan. A dynamic
min/max and residue reduction over a complete group
can select a frame before a second read if the
producer already retains the group for another
consumer, such as a spatial normalization stage.
Charge the new reduction, earliest metadata read,
allocation holding the original words, and the
conversion into the matrix operand format. Updating
an origin after narrow codes were issued requires
changing their interpretation. A new interpretation
preserves the original values only with compatible
codes or extra information such as a per-segment
record. A fallback cannot recover a lost prefix
solely from evidence that the final span was too
large.

In comparing the
[centered SDXL shortcut](#compare-shift-correction-with-the-sdxl-shortcut-control),
a local frame may compress the raw words yet fail
to provide a single origin for the full GroupNorm
group. Restoring words at its reader remains a
valid storage route. Exploiting the affine matrix
correction requires keeping each origin aligned to
the group or position that actually used it. At a
128-lane cut a byte code uses 128 bytes versus
256 bytes for BF16, before metadata and packing.
That does not double useful issue rate if the
control and candidate both issue one physical
packet or the reader must first regenerate the
whole BF16 vector.

## Share BF16 frame reduction reads without changing the fence

The [mergeable numeric summary](FORMAT.md#merge-exact-bf16-frame-evidence-in-the-producer-pass)
can be fed from the same raw BF16 lanes as a
normalization statistic. In the archived 32-group
shape, storing all summaries costs 164 bytes if
densely packed, or 256 bytes with an eight-byte
entry. These costs are separate from copies needed
in a reduction tree, headers and the original
normalization statistics. A partition can emit the
same summary as a serial scan. This permits overlap
with existing statistic reductions if their input
values and spatial group ownership match. It avoids
a second source traversal solely for choosing a
frame. Publication must still wait for the last
contributor used by the bound.

The [archived GroupNorm stream](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-groupnorm-stream/README.md)
has early groups that are already spatially complete
at its entry root and late groups constrained by
outstanding Conv1 contributions. A summary computed
by the producer can accompany the early roots. If
instrumentation starts only at the consumer, the
already saved normalization statistics cannot be
assumed to include the new descriptor. For the late
groups, the descriptor for the whole group remains
unavailable at an earlier partial transpose. The
raw storage used by that transpose cannot be
charged as narrow under a full-group dynamic frame
unless there is an independent early guarantee.

After a root, use a planned read of the retained
raw tensor to produce narrow codes. Examples are
the existing normalize-and-replace read or a
matching consumer read. If both would otherwise
emit their result directly without a retained buffer,
inserting a narrow backing store may add a new
write and subsequent read. If the operation instead
rewrites locations already storing raw words, only
the capacity after that rewrite and the bytes on later
reads can change. Earlier raw allocations and reads
are still present in the peak. Thus shared observation
alone does not alter the published barrier or prove
that a tight spatial fence fits. The physical change
to test is whether the later live interval rather
than the unavoidable initial raw interval is binding.

## Compare late shortcut recoding with early projection

The [archived SDXL shortcut frontier](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-shortcut-frontier/README.md)
already compares early projection, late projection with
raw backing, and static splits. Its 512-to-256 shortcut
on 1,024 rows has a 1 MiB raw interior and a 512 KiB
BF16 projected result. An exact one-byte residual
representation of the entire raw interior also has a
512 KiB payload. This does not fit the tested
128 KiB persistent allowance. At 512 KiB it fills
the allowance before any persistent header in the same
arena. An early projection occupies the same payload
without a residual frame header and can avoid issuing
the shortcut after the fence. It may also have an
earlier compute conflict. A pre-existing backing copy
offers a further static option with partial residency
and a later reread. The matched baseline therefore
need not retain the full raw tile on chip at all.

Across the entire first archived map the BF16 shortcut
input is 256 MiB and the projected result is 128 MiB.
An exact byte representation of all raw inputs would
also be 128 MiB before metadata. It cannot reside
entirely in the 64 MiB comparison arena across the
global barrier. A uniform four-bit payload would
already consume the full 64 MiB, leaving no headroom
there for nonzero header or other simultaneous state.
These are capacity exclusions conditional on whole-map
retention, not conclusions about partial allocation,
externally provided metadata or tiled reuse.
The [in-place witness](SERVICE.md#when-late-recoding-lowers-peak-reserved-storage)
cannot remove the initial raw working set when the
first GroupNorm reader still requires it. Consequently
the archive does not support a capacity advantage for
uniform whole-interior byte recoding on its own.
A candidate gain would have to use a selective
lower-width representation, other reuse of those
records, or a schedule with an early projection
conflict and cheaper recoded retention measured at
the same deadlines.

## Price partial shortcut projection against the static row split

For the
[archived K512/N256 SDXL shortcut](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-shortcut-frontier/README.md),
four K128 panels supply each row. A full BF16 raw
row costs 1,024 bytes, a final BF16 projected row
512 bytes and a literal full-width FP32
accumulator record 1,024 bytes. With two early
panels per row, retaining both the remaining
raw inputs and the accumulators costs 1,536 bytes
per row. Completing half the rows early would
retain 768 bytes per row on average while shifting
the same matrix panel work in the
[additive comparison](SERVICE.md#when-a-k-prefix-loses-to-completing-whole-rows).
The storage difference is 768 KiB across a
1,024-row tile, before banking and feedback
charges. Even if the unprocessed raw suffix can
be reread rather than retained, the partial
accumulator alone costs 1 MiB per tile before
spill and restore. The archive's 512 KiB
persistent allowance cannot hold all of it at
once under a literal record.

The archive explicitly compares whole-row
placements with early access to the shared
shortcut source. It supplies no K-suffix release
event that would prove the restrictive example
above for this particular shortcut. Before
adding a split-K continuation route, find such an
availability or resource asymmetry in the complete
reader graph, or show a faithful narrower
accumulator encoding that beats the prefix
threshold. If a producer can make a whole row
available earlier with a legal layout and the
same deadline, include that as a comparator.
An arithmetic count alone cannot remove the
preexisting row split or the source backing path.

## A reachable prefix family can exceed the row-split width

Use the [BF16 continuation construction](FORMAT.md#bf16-continuations-can-expose-fifteen-silent-fp32-bits)
to compare both choices at a K512/N128 cut. Split
K into two length-256 segments. In each segment
use one shared coordinate for the constant \(1\) or
\(-1\), two distinct coordinates per output for
127 outputs, and one padding coordinate. Fixed
weights are one on those selected coordinates of
each output column and zero elsewhere. The 128th
output is fixed zero. In the first half, choose the
two digit coordinates independently for each of the
127 outputs. In the second half allow the corresponding
independent suffix choices. Under the ordered FP32
reference this realizes the scalar construction in every
varying lane, with zero weights on other lanes
preserving the numeric state.

Any distinct pair of joint prefixes differs in some
lane. The suffix that cancels one prefix in that
lane witnesses different final numeric BF16 outputs.
The retained record therefore needs at least
\(127\cdot15=1905\) bits, or 239 whole bytes,
even with a shared encoder. This exceeds the
[half-whole-row threshold](SERVICE.md#when-a-k-prefix-loses-to-completing-whole-rows)
of \(128\cdot16/2=1024\) bits for the fixed-width
BF16 result contract and equal dense panel work.
The example is a finite counterexample to assuming that
an already-roundable accumulator can use a record below
that threshold. The sparse constructed coefficients
can permit a different schedule under a sparsity-aware
engine. The calculation neither describes the weights
of the archived SDXL shortcut nor proves its actual
continuation width. A cheaper prefix design requires
a bound on the actual attainable late terms, or a
different graph calendar that makes the whole-row
control unavailable.

## Establish continuation phase from operand metadata

The [BF16 phase certificate](FORMAT.md#a-phase-certificate-for-an-ordered-bf16-continuation)
needs two separate checks. First, certify that the
reference states stay within the chosen binade. For
a prefix range \([L,U]\) and independent safe
per-term bounds \([l_i,h_i]\), a sufficient condition
in the exact grid arithmetic is
\[
  [L+\sum_i\min(0,l_i),\ U+\sum_i\max(0,h_i)]
     \subseteq [2^E,2^{E+1}).
\]
This covers every ordered prefix, and induction
then validates the assumed exact FP32 additions
when the grid condition holds. The bound can be
tightened by checking scheduled block prefixes.
Positivity alone only supplies the lower bound;
it cannot exclude the
[midpoint-crossing case](FORMAT.md#positive-suffixes-can-still-cross-every-rounding-midpoint).

Second, certify the grid at the actual accumulation
boundary. For products represented as
\(a_jw_j2^{e_g}\) in a group with signed integer
codes and effective exponent \(e_g\), a precomputed
weight descriptor \(t_g=\min_j\nu_2(w_j)\) supplies
a lower bound \(e_g+t_g\) on the valuation of
every nonzero product; an activation valuation
bound can strengthen it. This is the
[existing product lattice test](FORMAT.md#a-matrix-accumulator-needs-a-different-phase-certificate)
applied before each finite accumulation update.
Compare the lower bound with \(E-7\) or \(E-6\)
for respectively a whole or even BF16 step.
Zero terms impose no condition. A post-product cast,
bias or scale needs the same check in the consumed
units. A late exponent field supports admission only
if it is available before the irrevocable retention
choice, or its producer guarantees a sufficient
bound in advance.

The check uses compiler-known weights and
producer range or scale metadata. It calls for no
second contraction. The retained code and tie tag
nevertheless need a receiver that can translate the
coarse suffix result before final publication. Price
that grid arithmetic, the metadata path and any
fallback. The common full-row BF16 result plus no
pending arithmetic remains the static control when
its dependencies permit earlier computation.

## Price bounded early BF16 state at a mixed reader

The [coupled feedback bound](FORMAT.md#coupled-nearest-even-feedback-bounds-early-rounding-drift)
gives an approximate continuation path when exact
phase admission fails. Establish that each exact
reference and candidate rounding input stays on a
shared uniform lattice. For a fixed positive FP32
binade it suffices to enclose both seeds in
\([L,U]\), derive per-term intervals
\([l_i,h_i]\), and require for each update \(t\)
that
\[
  \left[L+\sum_{i\le t} l_i-(t-1)u/2,\
        U+\sum_{i\le t} h_i+(t-1)u/2\right]
    \ \subseteq\ [2^E,\,2^{E+1}-u].
\]
The right interval is closed at the last FP32
lattice point of the binade. Induction gives
grid-consistent rounding and justifies using
\(u/2\) as each earlier rounding enclosure.
This is one conservative producer/weight
certificate. It can be tightened by using known
scheduled prefix ranges instead of independent
extrema. A range observation made after narrowing
cannot repair a certificate failure without a live
recovery route.

The final published lane error is bounded by the BF16
step \(g\), at most \(2^{-7}\) relative to a
positive reference lane in the same binade. This
per-lane allowance is not automatically an output
tolerance for a downstream linear projection,
attention, normalization or subtractive join.
Propagate it through the actual reader set, including
the reference denominator and its error metric. For
example, before a linear reader the signed box
\(|e_j|\le g_j\) gives the componentwise bound
\(|(We)_i|\le\sum_j|W_{ij}|g_j\), which may
overestimate the attainable errors. A later
cancellation can make the relative error large even
if the lane contract holds.

Keeping a BF16 seed uses fewer stored bits than a
literal FP32 continuation. If the static final
row already uses BF16, this seed width still does
not beat the
[fractional whole-row threshold](SERVICE.md#when-a-k-prefix-loses-to-completing-whole-rows)
for a proper prefix in the free-availability
model. A case for it needs a real K-release
constraint, a different finite representation, or
an independent data-movement advantage at the same
receiver deadline. No suffix phase query is
required for the stated approximate bound.

## Whole-map Conv2 checkpoints face a stricter threshold than BF16

The
[archived SDXL group dependency](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-groupnorm-k-dependency/README.md)
provides a cut where complete early rows are
unavailable. The 256-channel GroupNorm2 receives
two Conv1 panels. If the first one has completed
over its spatial support, nine of eighteen K128
steps of Conv2 are ready under the declared
channel-outer lowering, and one under the
spatial-outer lowering. The final eighteen-step sum
requires both producer panels. This is separate
from the K512/N256 shortcut that reads the
original raw source. Both K orders require their
own finite numerical reference. The archive's
shape trace does not verify a native order.

Take the original archive's generous 32.5 MiB
grant for all open checkpoints: 32 MiB of
global memory after the shortcut reservation
plus one donated local FP32 tile panel, with no
other use of those bytes. There are 262,144 rows
and 128 values per output panel. If each stored
value costs \(b\) bits, a choice to suspend
one whole-map panel before the common root needs
\(4b\) MiB, and both panels need \(8b\) MiB.
Thus full residency requires at most 8.125
bits per value for one panel or 4.0625 for two,
including all shared overhead assigned to that
arena. Treating every BF16 seed as valid, halving
FP32 is insufficient. A fixed eight-bit payload
for one panel leaves only 0.5 MiB for all
metadata and other live storage in this grant;
there is no proof that an eight-bit continuation
can meet the output contract.

On the archive's explicit backing write and
reread discipline, before headers and other costs:

| Record width | One panel extent | One panel excess round trip | Two panels extent | Two panels excess round trip |
|---:|---:|---:|---:|---:|
| 32 bits | 128 MiB | 191 MiB | 256 MiB | 447 MiB |
| 16 bits | 64 MiB | 63 MiB | 128 MiB | 191 MiB |
| 8 bits | 32 MiB | 0 MiB | 64 MiB | 63 MiB |

The off-chip figures are optimistic floors for this
retention choice, twice the positive excess above
the 32.5 MiB grant. They do not predict a completion
time. For an ideal one-panel 32-by-32 cohort the
same grant holds at most 65 exact FP32 cohorts or
130 BF16 cohorts, with no concurrent use of those
bytes. Whole-map residence, limited-cohort residence,
and a schedule that rereads or recomputes an
accumulator are distinct feasibility questions.

The
[exact finite-window comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-groupnorm-prefix-window/README.md)
already places two resident exact FP32 continuations
using in-place output compaction within the same
2 MiB result arena. At 32 B/tick its one-prefix
control finishes earlier than two despite that
capacity feasibility: intervening producer progress
also matters. At 128 and 256 B/tick the exact
two-resident candidate already wins its tested
windows. BF16 storage is therefore neither necessary
for those exact local witnesses nor sufficient for
whole-map residence. To justify a new profile,
identify a cohort for which exact FP32 state is
the binding allocation and extra early issue is
still deadline-feasible after charging observation,
conversion, restore and delayed producer service.
The [numeric bound](FORMAT.md#coupled-nearest-even-feedback-bounds-early-rounding-drift)
also needs the ordered reference and a certified
corridor for both trajectories, and the final mixed
reader needs a justified error allowance. The shape
and service archives do not establish those facts.

## Account for producer delay when adding a second SDXL prefix

In the
[archived exact SDXL window](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-groupnorm-prefix-window/README.md)
with two producer tail tiles and modeled DMA at
32 bytes per tick, subtract the second GroupNorm
release time from each final completion. This
compares each observed scheduled tail at its own
root, without assuming the root was unchanged:

| Placement | Root | Residual time to final completion | Final completion |
|---|---:|---:|---:|
| Preparation only | 499,568 | 505,072 | 1,004,640 |
| One resident prefix | 507,328 | 471,280 | 978,608 |
| Two resident, compact | 541,024 | 438,512 | 979,536 |

The first prefix saves 33,792 residual ticks and
delays the root by 7,760, for a 26,032-tick final
saving. The second saves 32,768 more residual ticks,
but delays the root by another 33,696, so final
completion is 928 ticks later than with one prefix.
This checks the decomposition numerically using
published model times. The alternatives have
different resource orders and the table does not
claim a common path graph for them. The
[fixed-order path criterion](SERVICE.md#early-work-must-cover-the-remaining-critical-paths)
is for screening a declared candidate placement, and
its [one-tick cut case](SERVICE.md#one-tick-of-earlier-finish-as-a-critical-subgraph-cut)
is useful only where early service is independently
available. Here the producer delay is already large
enough to defeat the second carry at this DMA
rate even when both exact records fit locally.

## Choose an early slot for the critical record that uses it

The [common-calendar cut test](SERVICE.md#a-critical-cut-must-fit-one-common-early-calendar)
distinguishes a port change useful for a missing
slot from extra service at the wrong time. In the
two-pair counterexample, increasing either eligible
slot capacity from one to two allows a full pair
to move, and that pair fits the two-byte carry
budget. Appending a free slot after the two action
windows does not help. Alternately, permitting
exactly one action of a pair to use a previously
unused capacity at the other slot gives a matching
without a port increase. Such a window extension
needs a concrete mechanism, such as earlier operand
release, delayed result capture or legal staging.
Retest the end-to-end numeric contract and address
lifetimes under that mechanism.

This is a fixed-port selection model that can be
used before changing an accelerator. Build windows
from operand readiness, port order and last safe
capture, and include producer reservations before
assigning early actions. If the model represents a
candidate in the
[SDXL prefix window comparison](ARCHITECTURE.md#account-for-producer-delay-when-adding-a-second-sdxl-prefix),
a longer prefix may also delay the common root,
and its writes and reads may require several ports.
Such a tile is not a unit early job. It needs the
complete placed dependency and service witness.
The cut remains a relaxation when the resulting
windows omit any such dependence.

## Preserve return identity when changing the phase path

A [fixed coupled assignment](SERVICE.md#when-a-bank-assignment-determines-the-return-slot)
can prove that moving stage boundaries or changing the
bank layout opens useful read/return pairs. In the
[distinct-latency case](SERVICE.md#distinct-return-latencies-can-make-an-aggregate-flow-lie),
a second eligible read at tick zero allows B to
return at tick one, and an additional return unit
at tick two allows both to finish with their given
latencies. A free return at tick three changes
neither solution unless the interface supports a
held continuation and the affected deadline allows
it. This separates adding raw bandwidth from
changing phase, a capability a compiler may supply
with existing routes and reservations.

The archived
[Winograd phase-return control](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-21-winograd-phase-return/README.md)
gives a downstream instance of the timing
distinction. Decoding the tags in its existing
inverse input service preserves the modeled first
corner at tick seven. Introducing an extra tick
only for the tagged return paths yields two
conflicts in the inherited update calendar at tick
seven. A uniform extra tick moves all updates and
removes those conflicts, with first corner at eight.
These are the archive's explicit return and
inverse slots, not a reconstruction of its hidden
read pipeline. Its arithmetic reference is the
separately rounded transform, so treating both
tagged and untagged paths alike requires preserving
that result and pricing the chosen decode and
any hold, not just summing read and write capacity.

## Select bypass, one held entry or more return service

In the [distinct-latency case](SERVICE.md#distinct-return-latencies-can-make-an-aggregate-flow-lie),
schedule the read of A at tick zero and that of B
at tick one. Both results are ready at tick two.
If both deadlines are tick two, enlarging the
buffer cannot make one return slot enough. If B can
return at tick three, and that slot exists on its
actual route, return A at two and B at three. The
[held-return test](SERVICE.md#joint-deadline-and-buffer-test-for-held-returns)
then needs one extra entry with direct bypass or
two entries at the transient cut if both arrivals
must first enter storage. The same stored numeric
results and deadlines distinguish the two designs.
An existing slot can replace either allocation only
when its last capture, new write and subsequent
read satisfy the same order.

Arbitrary access to the staged records matters.
With A ready at zero and due at two, B ready at
one and due at one, and one service unit at each of
ticks one and two, EDF returns B first. Strict FIFO
returns A first and misses B's deadline regardless
of queue depth. A legal direct bypass to B can
implement the successful ordering without treating
the entire FIFO as random access, provided its
destination is available. If route availability has
holes, even EDF may fail. For example, take all
records ready at zero, with eligible return slots
A in \(\{0,2\}\), B in \(\{0,3\}\), and C
only at 3. EDF picks A at zero and then cannot
finish B and C by three. The labeled assignment
B at zero, A at two, C at three works. Model the
actual route rather than treating a masked bank or
receiver as a larger interchangeable queue.

In the archived Winograd timing comparison the
first corner uses a fixed inverse service
requirement. Its later uniform return is known to
miss the original first-corner tick. The queue
construction gives no right to delay any required
tagged contribution past that tick. Only a
labeled placement that satisfies those exact inverse
updates can claim the held-return alternative.

## Trade a narrow held record against a late decoder

Consider \(j\) ready at tick 0 and due at tick 1,
with an exact four-byte representation that can
depart at either tick. Also allow a two-byte
representation with the same required reader
response, but whose only legal return is tick 1
because its decoder is delayed. Record \(k\)
uses a four-byte representation, arrives at
tick 1, and is also due then. There is one unit
return in each tick. The wide mode returns \(j\)
at zero and \(k\) at one. With direct forwarding
nothing remains held at the post-service cuts.
The narrow mode cannot meet both deadlines at any
capacity because the decoder pushes both returns
onto tick 1. If \(k\) instead has lifetime through
tick 2 and a free slot exists there, the narrow
mode can use tick 1, but \(k\)'s width must be
held past that service. The remaining bytes and
decoder windows determine the comparison in the
[joint format test](SERVICE.md#exact-joint-test-with-format-choices).
A format change may therefore harm capacity
despite reducing the bytes of its own record.

This is why a cheaper continuation from the
[BF16 feedback bound](FORMAT.md#coupled-nearest-even-feedback-bounds-early-rounding-drift)
must be tested at the late reader, including
whether the decoder is part of the existing
epilogue or creates a new dependency. In a
uniform full-word result arena a smaller logical
field still charges the allocated full word
unless packing, suballocation or in-place reuse is
proved. With distinct widths in a fungible arena,
scheduling fewer records at a cut is not equivalent
to holding fewer bytes. Compare mode changes and
ordinary priority changes under the same port,
readiness and numerical contract.

## Compare a causal hint with one byte of reservation

For the
[return-capacity obstruction](SERVICE.md#per-trace-return-feasibility-can-require-future-knowledge),
keep one return unit per tick and the two-byte
arena. An early hint must separate X and Y at
tick zero without consuming that return slot.
A message at tick one is already too late.
A three-byte arena with the fixed first choice A
instead admits both continuations. An extra legal
return unit at tick zero could return A and B
before either branch arrives, and a valid one-byte
format for B with the same return eligibility
would also remove this specific two-byte
obstruction: choose A first and the residual B
plus F in Y fit in two bytes. These compare one
early observation bit, memory reservation, early
service and a smaller numerical record under one
exact receiver contract. No claim follows if the
smaller record delays its decoder or the hint
changes the calendar used in the proof.

The
[archived destination experiment](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-late-tail-binding/README.md)
already compares a physically timed late credit
with alternative static placements. It illustrates
why the side information must be delivered while
the decision still has a legal slot, with a priced
route for the unresolved case. Its
credit is available at a different graph boundary;
it is not evidence that the bit in this constructed
calendar is exposed by SDXL. A useful ISA or
runtime hint should name its producer, latest
delivery, recipient and class of actions it actually
distinguishes before asking for support in hardware.
