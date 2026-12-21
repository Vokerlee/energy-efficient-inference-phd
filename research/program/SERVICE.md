# Last-reader ordering and deadline slack

[Architecture method](METHODS.md#one-device) · [Plan](PLAN.md)

A compiler can change where operands land without changing their
arithmetic. It can reuse a source slot once all its readers have
captured the operand. The alternative removes a copy or shrinks a
buffer only if its new port and overwrite constraints preserve the
receiver deadlines. This test connects the graph to both conditions.

## Representing a physical allocation

Fix one instruction and resource order, including bank admissions
and result service. Represent start and finish events by vertices.
For every precedence edge $u\to v$ with minimum delay $d_{uv}$
require $t_v\ge t_u+d_{uv}$. Charge read, write, transform, matrix,
vector and drain service on their actual resources. Represent each
port's fixed operation order by edges from a completion to the next
admission. Fixed-clock releases are constraints from a common time
origin. Add an edge from every old reader's capture to the new write
of its slot. A complete placement must include these edges or an
equivalent ownership check for every aliased allocation. The captured
state and the directed copy, if any, need their own lifetimes and slots.
A cycle with positive total delay makes the constraints infeasible.
For an acyclic event graph, its longest-path times give the earliest
schedule satisfying these declared constraints.

The placement and resource order are part of the proof. A time
calculation that accepts a high-water mark without accounting for
the simultaneously occupied addresses does not establish a feasible
layout. Port orders can include intentional idle slots required by
the operating policy. Service that breaks an assumed order, changes
a deadline, introduces additional readers or reallocates a hidden
buffer requires a new graph.

## Pricing an extra operation on a fixed order

For protected event $o$ with deadline $D_o$, let $\ell(p)$ be the sum
of baseline delays on a path $p$ from the time origin to $o$. Suppose
fixed additional service contributes $\delta_e\ge0$ to its assigned
edges, without changing the order or allocations. The same schedule
constraints still have a solution by every deadline exactly when
$$
\sum_{e\in p}\delta_e\le D_o-\ell(p)
$$
for every path to every protected endpoint. The earliest feasible
times follow by recomputing the longest paths. Checking only one
original critical path can miss a newly critical branch. A uniform
increase on every edge of a known subset can be screened by the
minimum available path slack divided by the number of affected edges
on that path, taken over paths with at least one affected edge.
The resulting bound is sufficient for all smaller edge delays.

When considering ring depth, build the overwrite constraints using
the chosen depth and address assignment. Producer backpressure can be
enforced by a credit returned after the last capture. Under a fixed
port order, the extra edges may delay ready writes and shift traffic.
The graph can certify which depths and charged service times meet
the declared endpoints. It cannot certify optimality across other
bank layouts or dispatcher orders. If a smaller depth delays the host
producer, count its retained bytes using the [producer-queue
rule](METHODS.md#when-pacing-moves-storage-to-the-producer).

## Required buffer credits at a repeating cadence

A repeating graph permits a check before expanding a long calendar.
Fix an operation placement and repeating resource orders. An edge
$e=(u,v,k_e,d_e)$ means that event $u$ in iteration $i$ must precede
event $v$ in iteration $i+k_e$ by at least $d_e$ ticks. The integer
lag $k_e\ge0$ counts iterations. Holds on a single port give
resource edges, while raw operands and output leases give ownership
edges. Ring overwrite edges have lags determined by depth and
the assignment of publications to slots. For a schedule repeating
with period $T$, write $t_v(i)=iT+\phi_v$. The phase constraints are
$$
\phi_v-\phi_u\ge d_e-k_e T.
$$
For each directed cycle $C$ of event types sum those inequalities:
$$
\sum_{e\in C}d_e\le T\sum_{e\in C} k_e .
$$
Conversely, if every cycle satisfies the bound, choose longest-path
potentials in the phase graph with edge weights $d_e-k_eT$ and
an artificial source of zero-weight edges. There is no positive
cycle, so deleting nonpositive cycles leaves maximal finite path
weights and those potentials satisfy every edge. With integer
durations and a whole-tick period, the phases are integer. This is
the usual cycle test for difference constraints. It proves
existence for the declared periodic placement. Startup constraints,
finite-horizon completion, stalls and physical address coverage
must be checked separately. A same-iteration output deadline can
be included as an edge back to its reference event with lag zero
and delay minus the deadline. The criterion remains valid for
those signed delays.

Cycles with no reusable credits can limit throughput even with
unbounded buffer space. At a fixed period, a cycle that uses two
independent ring-credit edges may instead require the sum of
their lags. If its total delay is $3T$, and its only iteration lags
come from two rings, two credits in each ring provide four units.
Reducing either ring to one still leaves three. Reducing both
leaves two and violates that cycle. The example is a constraint
from one cycle. Feasibility of either standalone reduction also
requires every other cycle to pass. Thus the useful design object
is the set of joint credit inequalities for one legal placement,
rather than a list of independent buffer depths. If a family
permits several placements per graph, take their union before
intersecting family requirements.

A practical early screen uses only one write event and a mandatory
reader. If a raw slot written in iteration $i$ is overwritten in
iteration $i+b$, and the earliest possible last capture of the
old value is $L$ ticks after the original write, that cycle needs
$bT\ge L$ when the write phase is fixed. For multi-phase arrivals,
apply the bound with the actual pair of phases and frame shifts.
On the [paced Wan address check](https://github.com/Vokerlee/tensor-inference-experiments/blob/9e007de655121e06b6edb611ba39c9431492dd77/reports/statistics/2026-12-20-wan-subframe-addresses/README.md)
a six-slot Winograd ring reuses the first slot at tick 1,280.
One mandatory reader cannot finish before tick 1,361 even in
the relaxed calendar. This excludes the six-slot ring without a
complete dispatch schedule. The seven-slot case is feasible in
the archived calendar. It does not follow from the single
inequality, which leaves all other readers, ports and output
deadlines to check.

For an architecture proposal, select a target period and compare
which cycles become binding when changing the matrix issue width,
capture time, port service or credit depth. A precision change
can move multiple edge delays at once. Count packing and
conversion as well as the cheaper matrix issues. This criterion
does not determine the legality of changing numerical precision.
Use the [receiver contract](METHODS.md#deriving-retention-bounds-from-a-final-output-contract)
for numerical validity before comparing period and space.

## Result for a connected LTX decoder

The [archived LTX pair](https://github.com/Vokerlee/tensor-inference-experiments/blob/6af2989f75017b753dd5b824d0878bdeebcff76d/reports/statistics/2026-12-20-ltx-direct-ring-capture/README.md)
uses direct ring capture for the K256 preparer across an exact
consumer path with fixed transform and arithmetic order. It retains
the full 2 MiB result arena and includes the preparer's 18,432 B
group, cold weights and intermediate materialization. At recorded
resolution 256, the 2 MiB ordinary control sets deadlines 422,728
and 841,360 model ticks. At 1.25 MiB, the 288-row direct route
finishes at 422,680 and 841,264. This saves 768 KiB of configured
argument arena relative to that control and leaves endpoint delay
margins of 48 and 96 ticks. The 512-row direct control also reaches
both deadlines, with margins of 12 and 24 ticks. Its success shows
that direct capture is needed to interpret the main saving:
changing ring depth is not the only enabling difference. A redesigned
direct path adding at most 48 and 96 ticks of propagated delay at
the respective endpoints of the 288-row schedule stays inside its
time envelope, provided the allocations and port order remain valid.
Those margins are on output delays, not free extra port operations.

At resolution 128 the 1.25 MiB direct plan misses both original
deadlines. The archive has a direct plan meeting both at 1.75 MiB.
A device intended for both captures cannot infer a sufficient
1.25 MiB cap from the resolution-256 schedule. This is an upper
bound on a feasible configuration within the tested menu and
deadlines. It is not a lower bound against all possible 1.25 MiB
implementations of the smaller shape.

The [SANA feedback replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
illustrates the role of paid service at a different graph boundary.
Free conversion permits a smaller reservation in one service order.
Paid conversion on the shared vector path misses protected deadlines,
and half-width accuracy for that projection is not established.
Thus a defensible circuit or ISA proposal needs both a placed credit
or commit event and a bounded cost on the affected paths. These
archives support restrictions on their service models. Timing and the
availability of producer backpressure in a deployed device remain open.

## Excluding all mixed lowerings under additive service budgets

Fix one interval in which the graph must complete an agreed set of
work units, for example disjoint output tiles with fixed boundaries
and independently available inputs. Certify the same receiver accuracy
for every admitted mode. Let $w_{im}\in\mathbb R^d_+$ give lower
bounds on the work required by mode $m$ of unit $i$ on the $d$ physical
resources. Examples include source read beats, matrix issues, FP32
returns and vector updates. Count work against the same available
capacities $B$ in this interval. If cross-unit reuse is allowed, ensure
the per-unit lower bounds can be charged without counting an access
more than once. Peak space is not additive work; include it in a
separate lifetime constraint.

For any nonnegative vector $\lambda$, every configuration with
these budgets must satisfy
$$
\sum_i\min_m\lambda^\top w_{im}\le\lambda^\top B.
$$
This follows by applying $\lambda$ to the work of the chosen modes.
The inequality holds for an arbitrary per-unit mixture, even selecting
with advance knowledge of all inputs, when the mode lists contain
all legal choices for the verified domain. It retains the coupling
between resources because the minimum uses one mode for the whole
weighted charge. Taking the best alternative separately for each
resource can miss impossibility on every implementable mode.

The inequalities exactly describe feasibility of the *fractional*
work model. Put $C=\sum_i\operatorname{conv}\{w_{im}\}_m$, where the
sum takes one point per unit. If $C$ has no point below $B$, minimize
$\|(w-B)_+\|_2^2$ on the compact convex set $C$. At a minimizer $w_*$,
$\lambda=(w_*-B)_+$ is nonzero and the first-order condition gives
$\lambda^\top w\ge\lambda^\top w_*$ for all $w\in C$. The right
side beats $\lambda^\top B$ by $\|\lambda\|_2^2$. The support
minimum on $C$ is exactly the sum above, so this $\lambda$ supplies
a certificate. Membership of the fractional set only makes the test
inconclusive about the integral modes and their schedules.

For independent units with exact measured work or certified upper
work bounds, the same relaxation also helps construct a *static*
baseline. Use variables $a_{im}\ge0$ summing to one per unit and
$d$ shared budget inequalities. At a basic feasible solution, at
most $n+d$ variables $a_{im}$ are positive, with $n$ units, because
the $n$ unit equations and $d$ resource equations with slack
variables span at most $n+d$ independent constraints. There are
at most $d$ fractional units. Choosing a single legal mode on
each adds at most the sum of those units' resource-wise ranges.
Reserving that much headroom before rounding makes the additive
count feasible. This construction still requires an issued schedule,
including setup, nonoverlappable service, bank allocation and output
deadlines. It is not a bound for switching per activation if a
batch loses reuse or changes the numerical contract.

### A consequence for mixed convolution paths

The [archived axis and width inventory](https://github.com/Vokerlee/tensor-inference-experiments/blob/32650528b2e6d286013bddf16a5d84f2960281c7/reports/2026-12-04-winograd-reduction-and-output-cost.md)
includes a matched $2\times2\times2$ output region at C128 and
K256. Under its external-accumulation contract each spatial and
full-3D path returns 64 partial vectors. Their vector sums and
inverse transforms use 80 and 112 additions, respectively.
For $n$ repetitions of those units with independent accounting,
any mixture of these two modes, with $k$ full-3D units, therefore
demands $64n$ return vectors and $80n+32k$ vector additions on
the counted resources. Under a vector budget $V$ the mixed
class cannot complete if $V<80n$. When $V\ge80n$, it admits at most
$\lfloor (V-80n)/32\rfloor$ full-3D units as a matter of work.
Choose a different feasible layout, widen vector service, or drop
the option of using full-3D in that region if preserving a proposed
minimum full-3D share exceeds the budget. A cheaper matrix
arithmetic mode cannot change this particular constraint while
it preserves the same return and reconstruction contract.

An internal accumulator, fewer externally visible reductions,
halo reuse, or one-axis lowering changes the mode table and may
bypass the restriction. The conclusion applies to the two stated
modes under one contract. It does not exclude other implementations.
The [archived mixed decoder control](https://github.com/Vokerlee/tensor-inference-experiments/blob/9bc4a50d93dabd04bd78a009f108d668340077a6/reports/2026-11-24-winograd.md)
establishes why a dynamic policy needs a strong static comparison,
while the inventory supplies only work counts for these two modes.
Compatible arithmetic and realized service must be established
before applying the budget to a device.

### A source-bank prediction checked on an archived convolution

Suppose a single-ported bank receives one write per slot for
$W$ consecutive slots starting at zero. All source words needed
by the trace have been written when reads begin. A read in
slot $t$ makes its word usable at timestamp $t+1$. Let $N(j)$
count distinct words at this bank whose first requested use is
due by issue offset $j$. For an issue stream starting at
timestamp $S$, the exact read constraint is
$$
S\ge W+\max_{j:N(j)>0}\{N(j)-j\}.
$$
By timestamp $S+j$, only $S+j-W$ read slots are available.
Conversely serve the distinct words from slot $W$ in deadline
order. The prefix inequalities ensure each word arrives by its
first use. Take the maximum across banks for a common start.
This construction requires enough live storage to keep the
words through their last uses, and assumes no cache-bank
access limit after a read. With a tighter live quota,
startup and residency must be solved jointly.

The [archived convolution fixture](https://github.com/Vokerlee/tensor-inference-experiments/blob/9b522d3bdc40303fc30015ea701c43684271c603/reports/statistics/2026-12-16-conv-bank-deadlines/README.md)
offers a direct check against archived schedules. Select a 6×6
source, 256 channels, K256, channel-aligned single-ported
banks and unit gap. In this case 32 channels form each bank
word, every pixel writes one word to each of eight banks and
$W=36$. Direct im2col issues at most one new word per bank
per slot and starts with one, so its prefix maximum is 1.
For Winograd F(2,3) the first coordinate requests four words
per bank. In the first tile the running counts when a new word
first appears are $4,6,8,10,11,12,14,15,16$ at offsets
$0,1,3,4,5,7,12,13,15$, respectively. The maximum difference
is 6. The second tile begins at offset 16 with 16 words already
requested. It introduces two words at offset 16 and two more by
offset 19, with at most eight new words overall. Before offset
19 the difference is at most 2, at offsets 19–20 it is at
most 1, and from offset 21 it is at most 3. The last two
tiles cannot exceed that maximum since their first offsets are
32 and 48 and their cumulative coverage is at most 32 and 36.

Thus the frozen prediction was a start of 37 and last source
request at 180 for im2col, and a start of 42 and last source
request at 105 for Winograd. The two archived rows match all
four timestamps. Each archived schedule uses a peak of 112
retained source words at that start, under the same cache
definition. Before opening the rows the prediction allowed all
288 source words to be kept. The smaller observed peak was
not needed to make the prediction. This transfer compares a
new analytical calculation to an existing modeled schedule;
it is not a new held-out hardware run.

This ordering reversal distinguishes an early-feed requirement
from a completed-source requirement. At the same stated source
quota, an enforced first issue by 40 admits only im2col at
these parameters, and a source completion by 120 with no
separate early-issue requirement admits only Winograd. The
test grants free prepared-operand staging and excludes
transform execution, arithmetic equivalence, weights, output
traffic and accumulator ports. A Winograd path has 75 slots
of source-completion margin against im2col in this comparison.
If a full schedule is expressible as that source timestamp plus
a counted nonnegative tail for each path, Winograd can absorb
less than 75 extra slots of *differential* tail and remain
strictly faster. If omitted work competes during issue, the
source prefix and complete schedule must instead be rebuilt.

### A transform service threshold for a local inverse

The [composed convolution calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/de6e24a3a9a61f2d519a27effd03be760d9d7ce2/reports/statistics/2026-12-16-conv-composed-service/README.md)
charges preparation, LHS transfer, matrix computation, FP32
returns, inverse transform, spatial output and a vector receiver.
Unlike the preceding source comparison, it captures each whole
source patch before preparing the tile. The archive reports
settings where fewer matrix issues still give a later receiver
output. Its warm-weight, fixed-order scope permits a closed
form for the transform service at which the ranking changes.

Use its 6×6, C64, K128, channel-aligned single-port case, with
two matrix slots per issue and tile readiness at 52, 60, 68
and 72. Let $a$ be the additional input transform duration
per tile and $v$ the inverse transform duration, in slots.
In the local-inverse route each of four tiles uses $p=16+a$
preparation slots, 16 external LHS slots, 32 matrix slots,
32 internal return slots, $v$ inverse slots, eight external
spatial output slots and four receiver slots. Distinct resource
orders are those of the archive. In particular all four LHS
sends are ordered before the first spatial output on the shared
external link. Warm weights do not consume delivery slots.

Because $p\ge16$ and the largest source-readiness gap is eight,
preparation proceeds without a bubble after the first tile.
The first internal return finishes at $52+p+16+32+32$ and
subsequent returns are spaced by $\max(p,32)$. Inverse
completions then have spacing $\max(p,32,v)$. The final
spatial output completes either eight slots after the final
inverse or 32 slots after the fourth LHS send, whichever is
later. The former bound is attained when it dominates because
inverse completions are separated by at least 32 slots. The
receiver adds four slots and cannot build a queue on eight-slot
emissions. Thus the last receiver completion obeys
$$
\begin{aligned}
T_{\rm local}
 &=\max\{144+p+v+3\max(p,32,v),\ 104+4p\}\
 &=160+a+v+3\max(16+a,32,v).
\end{aligned}
$$
The second term in the first line is dominated for all
nonnegative $a,v$. This is an interleaved-service calculation;
adding all transform work as a serial tail after the last
source issue would give a different threshold.

The direct calendar in this archived matched case
completes at 264. A strict win over this calendar occurs
exactly when $a+v<8$ in the fixed-order service model.
Indeed, $T_{\rm local}\ge256+a+v$, and $a+v<8$ guarantees
that 32 sets the spacing. The faster archived transform
setting, $a=\lceil64/16\rceil=4$ and $v=\lceil24/8\rceil=3$,
yields 263. The slower setting, $a=16$, $v=12$, yields
284. Both match the archive. With the faster transform it
takes only one unhidden slot to erase the local route's strict
win over im2col. The external-inverse route finishes at 279
in the faster setting. The observed local-inverse saving
therefore depends on the charged internal return link and a
narrow transform throughput range, in addition to the issue
reduction from 20 to 16 per tile.

This is a numerical threshold in model slots. Ledger
reservations and two transform-rate points are archived;
the timing formula alone does not certify buffers at every
other rate. A device claim also needs the same finite output
acceptance, evidence that the extra internal return and
inverse resources fit the comparison, and cold weight service
or a justified resident-weight contract. Under the archive's
weight size the direct route reserves five panels and the
local-inverse route sixteen. The analytical result narrows the
case worth testing: before adopting the local return path,
certify a shared quality and capacity contract while retaining
the strict service inequality. The archive excludes that
recommendation at its slower rate despite fewer matrix issues.

## Partial sums near the matrix array

Consider a fixed matrix issue order and the reference reduction
that rounds each K-block contribution and then merges contributions
in order. The array-side accumulator must implement those same
operations and boundaries. Carrying a previous partial directly into
a different fused K-block reduction need not be bitwise equivalent.
An external baseline forwards each block's completed FP32 vector
to a receiver which merges there. An array-side alternative keeps
one FP32 state per unfinished contraction, spills it between
updates if necessary, and forwards only the final vector and spills.
Use the same output acceptance and charge additions on the actual
execution units.

For contraction $i$ with $g_i$ K blocks, each consecutive pair of
updates specifies a gap in which the current state is live. Assume
an untouched state must either occupy one local slot for the full
gap or be written and later retrieved; all states have the same size
$r$. No second copy or recomputation is available. The separate
work space for inputs, active updates and port queues is already
reserved. Let $G$ count contractions and $H=\sum_i(g_i-1)$ count
gaps. If $s$ gaps spill, the array-side path transfers $G+s$ outgoing
vectors and $s$ incoming vectors across the same boundary. The
external baseline transfers $G+H$ outgoing partials. Consequently
$$
B_{\rm local}=r(G+2s),\qquad B_{\rm external}=r(G+H).
$$
On one shared bidirectional link, local merging saves traffic at this
boundary exactly when $2s<H$. On independent links, separately
check $G+s$ outbound service, $s$ inbound service, and the time
when each is needed. The external receiver's own storage, merge
operations and any off-boundary traffic still belong to the full
comparison. These byte counts do not give latency without a calendar.

### Selecting which partial sums stay local

For $q$ local idle-state slots, retain a set of gaps whose intervals
overlap at most $q$ at any time. A nonretained gap must spill. This
criterion is necessary from simultaneous occupancy and sufficient
for assigning the retained gaps to identical slots. Process the
interval starts in order and take a free slot after releasing
intervals that have ended. Any two adjacent retained gaps of one
state meet at the merge operation, whose staging and copy service
must also be priced. Fixed addresses for the entire reduction or
bank-restricted slots impose additional constraints.

The optimal work-only retention can be computed without enumerating
sets of spill decisions. Sort boundary times and connect consecutive
boundaries with edges of capacity $q$ and zero cost. For each gap
add an edge from its start to its end of capacity one and cost
minus its saving. Send $q$ integral units of flow from the first
boundary to the last. Each path is one slot. Taking a gap edge marks
it retained and that path cannot take another overlapping gap.
Conversely an allocation of retained gaps to slots gives these paths.
Thus the flow gives the best retained savings within this model.
For uniform FP32 states each gap has the same byte saving $2r$.
This procedure does not choose a new matrix order or guarantee that
the spill transfers fit their windows. The
[placed calendar](#representing-a-physical-allocation) checks those
requirements.

### A capacity threshold from the archived convolution geometry

The [2D convolution interface count](../../notes/supporting/convolution-lowering-feed-retirement-and-receiver-20261216.tex)
gives four direct contractions with five BF16 K128 issues each at
C64. Consider a fixed order that issues each of the five blocks across
the four contractions, with a nonempty weight-service interval
between consecutive sweeps. No partial waits in an uncharged
active latch during that interval. Its inter-update gaps can be
partitioned into four sets of four, all overlapping within each set
during that service interval. At every boundary
at most four contractions need idle state. For $0\le q\le4$, any
allocation must spill at least $4(4-q)$ gaps; following the same
$q$ contractions across all sweeps attains this bound. This is a
count derived for the declared sweep order, not a timing replay
of a complete convolution.

With 512 B N128 FP32 vectors, the external baseline has 20
transfers. Two local slots give 12 outward transfers and 8 reloads:
the total is still 20. Three slots give 8 outward transfers and 4
reloads, reducing the same shared-link traffic by 40%. Four slots
give 4 final vectors. The corresponding idle state budgets are
1,024 B, 1,536 B and 2,048 B, plus separately charged active
merge space. Thus adding just two slots has no work-count case for
replacing the external path on a shared link, even though its
return counter falls. An independent reload link changes this
decision. The port type and the issue order are jointly relevant.

The [archived SANA exact feedback and half-width comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
provides the realistic control for this interpretation. Exact reuse
changes the allocation without changing arithmetic. Granting free
conversion makes shorter feedback fit a different quota, but paid
conversion misses the tested endpoints. Together these cases support
an architecture condition: expose local partial-state slots only
when their count, reload path and merge service are sufficient for
an admitted placement. A fixed full-K order can avoid feedback
instead and must remain a competing static control. Numerical
precision, slot count and transfer width cannot be chosen from
the outgoing transaction count alone.

## A tradeoff across weight and accumulator orders

Changing the order can remove feedback by completing a contraction
before starting another. It can also increase weight programming.
The following bound allows arbitrary interleavings within a
restricted dense panel. Each of $T$ contractions needs the same
$M$ distinct weight blocks and preserves its own K order. The
initial programmed-weight store is cold and can hold $A<M$ blocks.
Count every transfer that programs a block, including a prefetch.
At most $q$ unfinished contraction states can be stored locally,
including the executing state at completion. Moving an unfinished
state to backing and retrieving it costs one spill pair. No
recomputation, free external state or alternative representation
of unfinished contractions is available in this comparison.

Linearize completion events and cut immediately after a completion.
At most $q-1$ other unfinished states remain in the local store:
just before the cut one slot belonged to the completing state.
For any subsequent block of $g\ge q$ completions, one of two
requirements applies.

- A contraction starts after the cut and also finishes in the block.
  Its required weights include at least $M-A$ blocks absent at the
  cut. Their programming is charged inside the block.
- Every contraction that completes in the block was already started
  at the cut. At least $g-q+1$ of their states are then in backing.
  Each must have been spilled and must later be recovered.

Take disjoint groups of $g$ completions and retain the complete
groups. The first complete group always charges at least $M$
programs in the cold model. Each later group either charges its
own programs or charges spill pairs of *different completed
contractions*. A spill that overlaps several boundaries can
therefore be assigned at most once. If $L$ is the total number of
programs and $S$ the number of spill pairs, for $T\ge g$ this gives
the necessary tradeoff
$$
\left\lfloor\frac{L-M}{M-A}\right\rfloor+
\left\lfloor\frac{S}{g-q+1}\right\rfloor
\ge \left\lfloor\frac{T}{g}\right\rfloor-1 .
$$
Changing $g$ gives several simultaneous bounds. The bound can
exclude a pair of programming and feedback budgets without
choosing the dispatch order. It is a lower bound, and neither
passing it nor separately attaining the two minima proves a
schedule. With $A=M$ the compulsory programming term no longer
distinguishes orders. With overlap, these are independent resource
budgets; summing their times requires a shared serialized service
assumption.

A stronger endpoint holds when there is exactly one programmed
weight slot, one program per block and a fixed K order. Every
contraction must use a block before the next block is programmed.
Otherwise it misses that required block. Across each of the
$M-1$ weight changes all $T$ contractions are unfinished and no more
than $q$ states are local. At least $(M-1)\max(0,T-q)$ inter-update
gaps must spill, since the cuts separate distinct K updates for
each contraction. Conversely, for $q=1$ and *no* spill the
contractions execute serially. If the K order is the same and uses
distinct blocks, each contraction goes from block 1 to block $M$,
with block $M$ distinct from block 1. The single programmed slot
then requires $TM$ programs for $M>1$. These endpoints depend on
one active programmed slot, not on the number of copies of
unprogrammed weights in upstream memory.

### Archived control and design implication

In the [ConvNeXt FC2 producer comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/ed213aeb59508aa3838d1e3df08ceca5618b30d8/reports/statistics/2026-12-20-gradient-streamed-landing/README.md),
48 rows are processed in groups of two and each group needs six
K128 blocks in order. With one active programmed tile, completing
row pairs in order gives $24\times6=144$ programs and keeps the
two current result vectors in the array context in the declared
optimistic control. By contrast the six-program K-major schedule
has $24\times5=120$ possible two-row feedback gaps and the
archived schedule materializes all of them. One pair occupies
two N128 FP32 vectors, or 1,024 B. The recorded writes and reloads
are 122,880 B in each direction. The comparison also changes
producer traversal, which is a reason to compare the complete
archived calendars when selecting a route.

The architectural implication is that local accumulation must be
compared with both more programmed-weight residency and a
different static issue order. If a candidate reduces partial
feedback with one local context by doing full K per row pair, it
does not retain the six-program advantage. If weights are
simultaneously usable across K from local storage, the endpoint
obstruction no longer applies. Both observations are conditional
on the declared counted boundaries, and say which assumptions
must be tested before proposing a new command or an additional
buffer. They do not equate modeled programming ticks with native
accelerator timing.

## Deriving simultaneous state from a protected deadline

Suppose a set of results must finish by $D$ and none can finish
before a shared release at $t$. Fix one serialized resource
and let $W$ be a lower bound on its work required for those
results. At most $U(t,D)$ service is available from the release
to the deadline. Then at least $(W-U(t,D))_+$ work must already
be done at the cut. For each unfinished result $i$ let $a_i(t)$
upper-bound its possible contribution to that earlier work.
If doing any of that work creates a state that must survive the
cut, a live set $J$ at that cut satisfies
$$
\sum_{i\in J} a_i(t)\ge (W-U(t,D))_+ .
$$
Minimizing the corresponding sum of state sizes yields a capacity
lower bound. With equal states and equal prior-work ceilings $a$,
at least $\lceil(W-U)_+/a\rceil$ states must survive.
If some necessary work can execute early without opening a
state, credit its maximum separately before applying the bound.
Backing, recomputation and free partially executed state change
the result and must be charged in the permitted class.
This proof only counts work. It relaxes shared-port interference
from other operations and last-read ordering. Passing the test
does not construct a schedule.

### Pressure at the first protected SANA tile

The [archived output projection](https://github.com/Vokerlee/tensor-inference-experiments/blob/fa694d39b3f1c9e18c22acf31630857713969bc5/reports/statistics/2026-12-20-sana-attention-output/README.md)
defines first projection as all nine N128 panels of the first
64 rows. Each panel has nine ordered K128 blocks. The last K
request depends on the final head group of the tile. The
[placed service model](https://github.com/Vokerlee/tensor-inference-experiments/blob/d117812272ab75f5060081502d9c42381bfba0f3/scripts/check_sana_attention_output.py)
charges 64 issue ticks and 128 programming ticks per block in
the wide profile, serially on one matrix resource. Keep that
programming and issue contract. Each partially begun panel has
an exact FP32 state until its next update. Count that state at
the cut in the allocated result budget, including an active
matrix state if it is charged there.

At the **recorded** first complete attention time
$t=1{,}547{,}697$, and protected first projection deadline
$D=1{,}555{,}361$, the remaining gap is 7,664 ticks.
Even granting it entirely to projection, the 81 K blocks need
15,552 matrix ticks, so at least 7,888 must precede the cut.
No panel can execute its last K block before that cut under the
declared task model, which programs and issues the block together
after the operands are ready. Each early panel contributes at
most $8\cdot192=1{,}536$ ticks. Five panels supply at most 7,680,
so at least **six partially computed panels** are necessary.
This conclusion covers arbitrary panel orders that obey these
conditions. It does not need the known trace with all nine panels
open.

The six exact $64\times128$ FP32 states occupy 192 KiB without
other co-live workspace. If they all use the early workspace,
any positive extra reservation at that cut makes a 192 KiB cap
infeasible. A dedicated active context outside this cap or
backing could relax that exclusion. Earlier attention could also
relax it: to fit at most five early panels, the last head must
arrive at least $15{,}552-5(1{,}536)=7{,}872$ ticks before the
first projection deadline, at tick 1,547,489 or earlier.
This is 208 ticks earlier than the recorded release. It is
a necessary threshold, with output and conflict service omitted.

The [feedback archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/536a9e4f8e2554163d441507edc0225c43b1e240/reports/statistics/2026-12-20-sana-output-feedback-lease/README.md)
shows a six-panel allocation of 208 KiB with additional
workspace. It gives no general exclusion for a different
upstream release time. The deadline used for attention in a
fair comparison is an upper bound and does not fix that actual
release. This calculation conditions on the given or later
release. Moving it earlier, overlapping weight programming
with issue, allowing backing, or changing the prepared arithmetic
defines a new hypothesis. In particular, merely narrowing the
matrix operand format with all of these conditions fixed need
not change the simultaneous FP32 state bound.

### Charge the mandatory tail before comparing levers

A stronger comparison reserves the compulsory tail after the
last matrix block needed for a protected output. If every legal
schedule in the declared class needs at least $L$ ticks after
that last block, the available interval for the matrix demand
ends at $D-L$. The last relevant block may belong to any panel.
Use a tail lower bound valid for each such panel. A route that
overlaps some of the tail with matrix execution can use its
shorter remaining chain if that overlap is legal and paid.

The placed SANA output epilogue above gives a 576-tick bound in
its wide profile. Following the final matrix block, the modeled
last panel needs a 128-tick FP32 return (32,768 B at 256 B/tick),
a 64-tick exact raw residual read (16,384 B at 256 B/tick),
320 ticks of vector bias, gate and addition, and a 64-tick
output transfer. These edges are serial for that panel in the
archived implementation. A residual prefetched under a different
contract would change the chain and the live footprint.

This leaves at most $7{,}664-576=7{,}088$ matrix ticks from the
recorded first-attention release. At most five early panels
leave at least $81-5\cdot8=41$ blocks after that release.
Their ordinary matrix service is $41\cdot192=7{,}872$ ticks.
The deficit is therefore at least **784 ticks**, independently
of how those panels are ordered within the placed service class.
The earlier 208-tick bound granted a free epilogue, so it remains
valid as a weaker necessary condition.

The same deficit prices alternatives in comparable units. Each
line eliminates the *necessary* deficit with the other inputs
held fixed. None supplies a sufficient schedule.

| Proposed change | Necessary threshold for a solution with at most five early panels |
|---|---|
| Earlier final-head release | Advance it by at least 784 ticks, to 1,546,913 or earlier. Preserve upstream protected outputs and charge any added buffering. |
| Remove programming work from the post-release critical resource | Save at least 784 matrix ticks, for example by avoiding at least seven complete 128-tick programming services among the remaining blocks. Preloading into argument SRAM alone does not remove array programming. |
| Increase uniform programming service | With all 41 programs unavoidable and all issue service unchanged, grant at most 108 ticks per 32 KiB programming transaction, requiring at least 304 B/tick under whole-byte, whole-tick service. |
| Allow and store a sixth early panel | Keep a proof of the encoded state and charge every other live role. If the original 16 KiB staging reservation remains, six independent $64\times128$ states can use at most 29 bits per value under 192 KiB, even before metadata or extra codec scratch. |

A partially overlapping alternative can combine these levers.
For instance let $\Delta_t$ advance release, $\Delta_m$
remove post-release matrix work, and $\Delta_L$ shorten the
last-panel chain. Their sum must reach 784 in this five-panel
relaxation when no other assumption changes. This is a joint
bound on the three improvements; scoring each one by a
standalone arbitrary latency limit would miss valid combinations.

The result defines a comparison to a strong software control.
A change to upstream placement that releases the needed data
early enough should compete against a new accumulator or
programming mechanism. There is no proof that an upstream
candidate achieves this advance while preserving all deadlines
and ports. The archive's separate fenced run reaches first
attention earlier, but runs a different downstream schedule and
misses the protected projection time. Use its upstream placement
only as a candidate, and verify one combined placed calendar
before borrowing its timing for a new route. This qualification
applies equally to any predicted compression or hardware
service improvement.

## Obtaining an early residue from the ordinary K reads

The [sparse residue projection](FORMAT.md#sparse-early-residue-service-for-a-dense-matrix-result)
identifies the activation columns needed by a checkpoint
decision. The next question is whether their reads can
serve both the observation and the original contraction
before its deadline. A software placement can alter
order without reading the data twice. It cannot change
the physical bank service available to that placement.

First use an ideal block interface where a common
permutation of the K columns and their weight partners is
legal, each block admits up to $K$ distinct columns, and
any column can be supplied within that block. Assume the
chosen arithmetic permits this order under the same exact
receiver contract. Let panel $p$ need column subset $S_p$
for its residue observation by the end of block $d_p$.
The deadline is after subtracting the paid reduction of
the observed low bits and its metadata delivery. Then a
common order exists precisely when for every deadline $t$
$$
\left|\bigcup_{p:d_p\le t}S_p\right|\le Kt.
$$
Necessity follows because the prefix contains at most
$Kt$ columns. For sufficiency assign each needed column
its earliest panel deadline and pack in nondecreasing
deadline order. Columns shared by panels appear once.
Give ordinary columns the common final block deadline
and fill unused positions. If the read tap and layout
exist, this is a compiler witness using the same number
of ordinary matrix issues. A fixed K recurrence whose
floating result depends on order needs a numerical
equivalence proof before using the permutation.

Now fix actual source-word addresses, one read per
distinct source word and a bank calendar. A read produces
a word that can supply one or more activation columns.
Each word $w$ has release $r_w$ and deadline $d_w$,
the earlier of its first ordinary use and every required
observation capture that depends on it. Let $U_b$ be the
available read slots of its bank after reserving writes
and all other required traffic. Restrict each word window
to the declared calendar. A word can use any slot in its
restricted window. At the read-service level, an exact
per-bank test is
$$
\#\{w:\operatorname{bank}(w)=b, r_w\ge l, d_w\le u\}
\ \le\ |U_b\cap[l,u]|
\quad\text{for all integer time intervals }[l,u].
$$
Also reject a word with an empty feasible slot window.
Necessity charges the words forced into each interval.
For sufficiency, form the unit read matching onto the
available slots in time order. Each job has a contiguous
neighborhood in that list. The union of neighborhoods
of any set of jobs decomposes into contiguous slot
components. A job belongs to just one component. For
each component, extend its time interval to include
unavailable slots up to the nearest available slots
outside it, without including those outside slots.
The windows of its jobs are contained in the extended
interval. The inequality ensures their count does
not exceed the component's available slots. Hall's
condition follows. A bank with no available outside
slot uses the appropriate end of the declared calendar.
The test grants eager capture and enough retention
through each last use. Operand assembly, address
generation, holding capacity and conflicts at shared
service still have to appear in the joint schedule.

### A rotated im2col source layout changes the answer

Use an integer-exact 3×3 convolution with 128 input
channels. A bank word holds 32 source channels.
Suppose the nonzero weights modulo 16 of one output
panel depend on one channel in the first chunk at each
of four positions $(0,0),(0,1),(0,2),(1,2)$ in its
window; all other coefficients are divisible by 16.
The four words can form the first K128 block by
permuting the paired activation columns and weights.
For example choose the odd weights to be one, all
remaining weight magnitudes at most 16 and activation
magnitudes at most 15. The exact products and partials
then fit FP32 throughout either traversal. The ordinary
convolution is unchanged by the permutation in that
domain. The observation can use the four residue
inputs without an extra matrix multiplication.

Use the word-to-bank rules of the
[archived bank comparison](#a-source-bank-prediction-checked-on-an-archived-convolution).
Counting from a point at which all four words are
available, suppose only one read slot per bank remains
before the observation capture deadline. With
channel-aligned banking all four first-chunk words
share bank zero. A four-read demand must fit its one
slot, so no change of the logical K order alone can
meet the deadline. Under rotating banking their
bank indices are respectively zero, one, two and
three. All four can be captured in the same slot.
Use those captures as the first block, retain them
through its use, and reserve sufficient later slots
for the remaining ordinary words. The counterfactual
layout comparison grants that both producer layouts
are populated by the stated release time; converting
a live existing layout would have an additional cost.
The algebra and bank service deduction are analytical
and use the archived mapping only, not its measured
completion times.

This separates a free choice of K order, a change of
compiler layout, and a genuinely new read path. A
compiler-only solution exists when the producer layout
and its ordinary captures meet the deadline with
charged holding and metadata service. If active
bank conflicts or late release prevent any such
solution, an extra reader is useful only if it
adds enough *eligible* service before that deadline
to cross the interval bound. The sparse support count
alone cannot answer which case holds. A Winograd
lowering changes which source words define the
observation and when transforms produce them. Its
phase certificate and calendar must be rebuilt rather
than inherited from the im2col order.

## What reversible preparation buys before a lowering is chosen

A shared preparation can reduce the work that remains
after the choice of im2col or Winograd. Whether it reduces
the information held at that point is a separate question.
If the retained representation has to recover the entire
captured patch, a reversible transform of $n$ independent
$B$-bit codes needs at least $nB$ bits. There are exactly
$2^{nB}$ possible source patches, every one requiring a
different code under this contract. A reversible transform
meets that bound with a suitable packing. It can change
when arithmetic occurs and which representation is convenient
to access, while leaving the number of exact source states
unchanged. If only final receiver outputs must be preserved,
the lower bound instead concerns the
[distinctions the receiver requires](METHODS.md#required-information-with-delayed-readers).
Recovering the full patch is then an extra constraint.

The [preselected reversible preparation archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/7b44cb6d8c97e2d89524c29b7e447fa5fe88e924/reports/statistics/2026-12-16-conv-modular-common-state/README.md)
checks this distinction on an exact integer carrier. It
keeps an anchor and a modular difference; restoring an
ordinary Winograd difference requires its carry or borrow.
The archive verifies the arithmetic exhaustively on code
pairs and compares two forms of ownership. A tile-local
replacement of a sealed 6×6, C64, B8 case uses the
same 4,096 B as the sealed raw control. If raw backing
remains live for overlapping tiles, taking ownership of
a separate reversible copy cannot remove that backing.
The same archive prices a difference side buffer at
3,840 B including 2,304 B for the resident raw source.
A tile-local payload saving and an upstream release
are different obligations. Neither figure bounds the
peak during preparation without a placement and an
overwrite schedule.

### A strict preparation-time crossover

For a fixed preparation route, let $P$ be its charged
work before the branch can proceed, $\delta$ the time
when the branch choice becomes available, and $R_j$
the remaining work for branch $j$. Consider a phase
contract in which preparation begins at time zero,
the choice is independent of it, and the remaining
work begins only when both the choice and preparation
are complete. A fixed committed route then has
worst-case completion
$$
T(\delta)=\max(\delta,P)+\max_j R_j.
$$
Compare to a raw route with no preparation and worst
remaining work $R_0$. If
$\Delta=R_0-\max_j R_j>0$, the prepared route finishes
strictly earlier exactly when $\delta>P-\Delta$.
This uses elapsed time under a precisely stated phase
order, before multiplying service by a rate or treating
the reduction as energy. If early work delays the
producer of the choice or shares its resource, this
overlap identity has to be replaced by a joint calendar.

In the archived 4,096 B sealed case, raw takes
$(P,R_{\rm direct},R_{\rm Winograd})=(0,0,64)$.
The reversible carrier takes $(16,16,52)$ in the same
modeled work slots. Thus its strict worst-preparation
crossover is $\delta>4$ slots; for $\delta\ge16$ its
advantage is twelve slots. A direct-only decision
would favor the raw representation in this sealed
comparison. There is also more total worst-branch
preparation work in the carrier, 68 against 64, so the
interval advantage comes from performing paid work
during authorized waiting. It does not show less
arithmetic. Conversely the width-preserving carrier
has a witness that avoids the 6,144 B sealed exact
difference representation, with a different recovery
cost. These are deductions from the archived
preparation inventories, not a full accelerator timing
test.

The re-usable criterion is to compare same-state raw,
shared-side-buffer and replacement routes at the
actual ownership cut. First remove any path that
assumes a source release after just producing a
second copy. Then price the flexibility to take the
direct or transformed path after observing the choice.
A different retained representation can be justified
only if it frees a real reservation, reduces a priced
critical interval, or both under that same control.

## When phased matrix returns change the convolution decision

The [archived composed calendar](#a-transform-service-threshold-for-a-local-inverse)
commits all sixteen transformed products before starting
the local return stage. Even with zero transform work, its
first local-inverse tile needs at least 160 slots, versus
144 for archived im2col. Changing only the link order
cannot remove that first-output obstruction: the first
local product tile is not available at the vector unit
until the full serialized drain ends. The issue here is
when the matrix producer releases a vector, independently
of how many vectors the inverse must retain.

Consider the same 6×6, C64, K128 geometry and source
readiness, warm weight panels, whole-tile operand preparation
and whole-tile receiver service. Change the producer
contract so a final FP32 vector is available at the end of
each completed reduction and its return can overlap later
matrix issues. The receiving and matrix stages remain
independent. Permit any external link order respecting
dependencies, at the same rates as the archive. Keep
contiguous, non-interleaved matrix service within each
tile. An input transform still takes four additional slots.
The local inverse uses four slots for its 24 vector adds:
eight first horizontal adds, eight second horizontal adds,
four first vertical adds and four second vertical adds.
This respects the archive's limit of eight adds per slot
and accounts for the dependence depth in the ordinary
separable implementation.

For the local inverse, prepare the four tiles during
slots 52–72, 72–92, 92–112 and 112–132, written as
half-open intervals. Send LHS tiles 1–3 at 72–88,
92–108 and 112–128. Execute consecutive matrix tiles
from 88 to 216, each taking 32 slots. Completed planes
use the internal link for two slots apiece. The last plane
of each tile arrives at 122, 154, 186 and 218. The inverse
then completes at 126, 158, 190 and 222. Emit the four
spatial tiles at 128–136, 158–166, 190–198 and 222–230.
LHS tile 4 uses 136–152, so the first spatial emission
does not delay its matrix start at 184. The first and last
receivers finish at **140 and 234**. With an effective
inverse-and-ready delay $v$ per tile after its final
internal return, the same schedule family finishes
the first tile at $\max(128,122+v)+12$ and the last
at $230+v$ for $0\le v\le 9$: start the first
emission as soon as both inputs are ready and schedule
LHS tile 4 after it.

Retiming the direct comparator under the same new producer
contract matters. Prepare it on the same four intervals.
Send the first two LHS tiles at 72–92 and 92–112. Each
direct tile needs 40 matrix slots and each spatial
result becomes available after five issues, or ten slots.
Matrix service runs consecutively from 92 to 252.
Return the four results of tile 1 at 112–114, 114–116,
122–124 and 132–134. Send LHS tiles 3 and 4 at 134–154
and 154–174. Return tile 2 at 174–182, then tiles 3 and
4 as each result becomes available. The final result is
returned at 252–254. Charging the same four receiver
slots after each complete spatial tile gives **138 and
258**. These direct first and last times are tight under
the declared batching contract. The first matrix tile
cannot start before 92. Completing one tile or all tiles
takes at least 40 or 160 matrix slots, respectively, and
its last output incurs two return and four receiver slots.
Thus the phased local path saves 24 slots at the end but
still misses a 138-slot first-tile deadline. For example,
deadlines of 140 for the first tile and 240 for the last
are met by the displayed local schedule and are impossible
for this direct lowering in the stated class.

The shared boundary carries 24,576 B for the local path
and 28,672 B for direct, including all LHS and spatial
returns. Local adds 32,768 B of internal returns. Both
schedules can conservatively reserve all four tiles'
temporary data. Local arguments take at most
$16\cdot32{,}768+4(4{,}096+8{,}192)=573{,}440$ B,
including warm weights, LHS vectors, captured FP32 source
and its separate transform intermediate. Local results
and neighboring staging take at most 102,400 B with space
for all 16 products, all 24 inverse additions, both copies
of the four spatial vectors per tile and a separate
512 B return latch per tile, rounded up. Direct requires
five resident panels and no inverse workspace. These
reservations fit the respective 2 MiB budgets. They are
conservative capacities, not port counts: the proof
requires the stated independent local return access,
a vector unit and state ports that sustain the explicit
four-slot inverse, and an external arbiter supporting
the listed order. If the matrix producer exports a
whole batch atomically, these schedules do not apply.

There is a common exact-value witness on the
[bounded integer family](ARCHITECTURE.md#when-a-local-inverse-changes-the-device-service-budget)
with zero padding from 64 to 128 reduction lanes for
the transformed convolution. Direct and transformed
operations then have equal spatial outputs, excluding
signed-zero distinctions. The timing result is a
deduction from archived inputs and a modified producer
contract. It is not a recorded device or model run,
and it does not establish a win over direct paths with
different input preparation granularity or matrix mappings.

### Operand granularity can remove the inverse requirement

Keep the geometry, exact-value contract, phased result
release and receiver of the preceding comparison.
Now let direct convolution prepare and send a contiguous
first fragment of $b$ LHS vectors from each 20-vector
tile before preparing the whole tile. There are two
nonpreempted transfer fragments, of lengths $b$ and
$20-b$. A fragment must be prepared and delivered
before the matrix engine uses it. Both preparation
and the external link supply one LHS vector per slot.
The bank-side capture times, matrix order and
per-vector return interface are unchanged.

If the first source patch is ready at $r$, the earliest
first matrix issue is $r+2b$ when the whole first fragment
must be packed before it is sent. If the run contains
$M$ matrix issues of $m$ slots each, completion is at least
$r+2b+mM+w$, where $w$ is the mandatory return and
receiver tail after the final issue. This follows by
precedence on the first fragment and by conservation of
matrix service. It applies even with unlimited overlap
after the first issue. In the archived geometry
$(r,M,m,w)=(52,80,2,6)$. A last-output deadline of 240
requires $b\le11$. This rules out any larger mandatory
initial fragment in this class, including the original
whole-tile contract ($b=20$).

The condition is tight for the deadline pair 140 and 240.
For $b=10$ or $11$, set $t=52+2b$. Preparation uses
the original intervals starting at 52, 72, 92 and 112.
Run the four matrix tiles consecutively over
$[t,t+160)$, with 40 matrix slots per tile. The external
link has the following schedule before the third tile
starts returning data. Intervals are half-open.

| Link operation | Interval or intervals |
|---|---|
| Tile 1 LHS fragments | $[52+b,t)$, $[t,72+b)$ |
| First tile 2 LHS fragment | $[72+b,t+20)$ |
| First two tile 1 results | $[t+20,t+24)$ |
| Second tile 2 LHS fragment | $[t+24,t+44-b)$ |
| Third and fourth tile 1 results | $[t+44-b,t+46-b)$, $[t+40,t+42)$ |
| Tile 3 and tile 4 LHS | $[t+42,t+62)$, $[t+62,t+82)$ |
| All four tile 2 results | $[t+82,t+90)$ |

The fragment release times are respected. In particular,
the last fragment of tile 1 has arrived by the time its
first $b$ issues finish, and later tiles have both fragments
ready before their first matrix issue. Tile 3 begins
returning results at $t+90$. From then on one result
is ready every ten slots until $t+160$, so each
two-slot send fits. After a tile's fourth result arrives,
the receiver consumes four slots. The first and last
receivers finish at $t+46$ and $t+166$. This gives
**120/240** for $b=11$, or **118/238** when splitting
at a natural boundary of two spatial reductions ($b=10$).
These times attain the mandatory head, matrix work and
tail bounds for both outputs.

The schedule uses the same $28{,}672$ B on the shared
boundary as batched direct execution. It does not add
a transform or a local return link. A conservative
direct argument reservation is
$5\cdot32{,}768+4(20\cdot256+16\cdot64\cdot4)
=200{,}704$ B, covering warm weights, fully staged
LHS tiles and FP32 source captures. Keeping four
spatial result vectors per tile in each of two
domains, plus one explicit 512 B outlet latch per
tile, uses 18,432 B across the two domains. These
reservations fit the respective budgets. Transferring
the first fragment while preparing the rest requires
independent staging access or separate banks, with
no added turnaround on the stated link. The local
inverse from the previous section still finishes
earlier on the last tile (234), but it is no longer
required to meet the pair of deadlines if the direct
operand interface admits the split. A transformed
schedule with finer operand preparation could also
improve, which is relevant if minimizing latency
rather than testing feasibility of the given deadlines.

This replacement compares two capabilities for the same
exact contract: advancing first-fragment publication on the
argument side or adding local inversion on the result side.
An allocation that assumes both capable paths without
charging their ports has lost the device decision.
The example identifies a feasible alternative and an
impossibility boundary for one contract, not an observed
publication capability of a physical device.

## Replacing a timed region under bounded release skew

Consider two feasible implementations of a region,
potentially containing matrix operations, nonlinear
vector operations and joins. Require the same values
for all externally visible readers, or a separately
proved common downstream acceptance relation for all
allowed inputs. For each implementation fix a
resource order and a feasible address placement.
Expose every event at which a dependency crosses the
boundary, including an entry or exit caused by a
shared resource order or overwrite protection.
Assume acyclic combined event graphs, with outside
dependencies unchanged. A private instance must
also fit the same reserved resource capacities.

Let $K_A(o,i)$ be the longest delay from input
boundary event $i$ to output boundary event $o$ in
implementation $A$, using $-\infty$ when no path
exists, and similarly for implementation $B$. Each
output is reachable from at least one entry. Use a
time-origin event to represent absolute reservations
when needed. With entry times $r$, the earliest exit
time is $f_A(o;r)=\max_i(r_i+K_A(o,i))$.
This boundary representation is a specialization
of the classical [max-plus system model](../../literature/papers/1992-baccelli-synchronization-linearity.md).
Fixing resource orders matters: it resolves internal
arbitration before forming the boundary table.

Assume the allowed release vectors are specified by
consistent pairwise bounds $r_i-r_k\le c_{ik}$.
Take the shortest-path closure of the bounds, so every
$c_{ik}$ is tight, $c_{ii}=0$ and all $c_{ik}$ are finite.
Common translation is immaterial. The exact largest
lateness of $A$ relative to $B$ at exit $o$ is
$$
\sup_r\bigl(f_A(o;r)-f_B(o;r)\bigr)
=\max_i\left(K_A(o,i)-\max_k\bigl(K_B(o,k)-c_{ik}\bigr)\right).
$$
For each $i$, the inner maximum lower-bounds
$f_B(o;r)-r_i$ over every allowed release vector.
It is attained by choosing $r_k=-c_{ik}$ for all
$k$: the triangle inequalities for the closed bounds
make this release vector feasible. A common shift
can set the origin back to zero. Maximizing over the
finitely many candidate entry terms gives the identity.
Thus the criterion tests dominance exactly and
supplies a concrete release vector when a candidate
fails. For unrestricted independent entry shifts,
the corresponding criterion is componentwise
comparison of the boundary tables. To prove a fixed
deadline instead of dominance over another route,
include its anchor time as an entry and replace
$f_B(o;r)$ by that entry plus the allowed offset.

If the criterion is nonpositive at every exposed
exit, the replacement cannot delay the unchanged
outside allocation on a release domain maintained
at its entries. Each outside event is monotone in
its predecessor times. In an acyclic composition,
one propagates that inequality through the exposed
event graph. Where an entry depends on an earlier
exit, the release domain must also hold for the
replacement's resulting entries. For an exact reader
this allows testing mixed tensor graphs without
assuming their numeric operators are linear. The
timing table models dependencies and fixed service,
while output equivalence is a separate proof.

For example, one route exits at $\max(r_1+2,r_2)$
and the other at $r_1+3$. The former is no later
throughout a domain with $r_2-r_1\le3$, even though
its boundary path from $r_2$ is absent in the other
route. Permitting $r_2=r_1+4$ reverses the order.
This explains why a common producer readiness
vector does not certify the same choice at a changed
input interface. If the required property is a
deadline pair, a route can pass those deadlines
without dominating another route at every exit.

**A resource boundary counterexample.** An isolated
route that occupies a shared link for three slots
finishes earlier than a route taking four slots on
a private path. Suppose both compute the same
boundary value, due at time 4. A separate reader
released at time 1 needs that link for one slot
by time 2. If the three-slot transfer cannot be
preempted, it must either delay the reader or run
from time 2 and miss time 4. The private path and
reader meet both deadlines. A summary exposing
only data arrivals and completions cannot justify
replacing the private path by the isolated faster
one. Exposing the shared-link order and the reader
deadline reveals why the substitution fails. The
same issue arises with a live checkpoint slot
whose next write is not represented at the cut.

## Joint admission against correlated certificate failures

Consider a fixed candidate calendar using a narrow
state only when a source certificate succeeds. Group
items that share a certificate, so failure of a group
may affect all of its items. Let $\mathcal F$ contain
the admissible sets of failing groups. The set constraint
is part of the numeric and producer contract. An
empirical mean success rate does not bound it.

Use a binding contingency rule for every failed group:
some records widen at their prescribed locations in
time, and other items take a predeclared exact alternate
route. Include the unchanged work and a capacity
reservation $B_0(t)$ for narrow records, common state and
bounded alternate-route staging. For group $g$, let
$b_g(t)$ be the additional live bytes charged to this
rule. Start a reservation no later than its first
possible use and include any overlap while replacing a
record. The layout here uses a fungible allocation model
with explicit aligned slot sizes. A bank or address order
can impose additional constraints.

Assume that after charging common work, each alternate
route reduces to independent transfer requests on one
residual link. Request $j$ needs $p_j$ indivisible
service slots, each of which can be scheduled separately
inside $[r_j,d_j)$. Release times include the arrival
of the certificate, production and address availability;
deadlines include the mandatory work after the transfer.
The requests are revealed by their release times.
Let $C(I)$ be the number of unreserved link slots in
calendar interval $I$. If each request belongs to a
group $g(j)$, two exact conditions for this rule are
$$
B_0(t)+\max_{F\in\mathcal F}\sum_{g\in F}b_g(t)
\le B_{\mathrm{cap}} \qquad\text{for all }t,
$$
and
$$
\max_{F\in\mathcal F}
\sum_{\substack{g(j)\in F\\[r_j,d_j)\subseteq I}}p_j
\le C(I) \qquad\text{for all calendar intervals }I.
$$
The first condition counts a simultaneous inventory.
The second is necessary because requests whose whole
windows lie in $I$ cannot be served outside it. It is
also sufficient under the stated link model. Whenever
some available slot can serve pending work, dispatch
the request with earliest deadline. If a deadline $d$
is missed, look back to the last available slot in
which the dispatcher served no request due by $d$.
The slots after it and before $d$ are all used for
requests due by $d$. Every request contributing to
that overload was released after the last such slot,
because it could not have been pending then. If there
was no such slot, take the start of the calendar.
The resulting interval violates the second inequality.
The same online dispatch rule works for every admissible
failure set without using future certificate values.

For a contract permitting any $h$ groups to fail
simultaneously, compute the maxima by adding the $h$
largest group contributions separately for each
time or interval (or all contributions when fewer
than $h$ exist). There is no assumption of independence
within or between groups. With a known partition
into independent quotas, use the same sum inside
each partition. Without a proved quota, charge every
group that can fail in the interval. The test prices
a specified rule, rather than optimizing alternative
assignments. Nonpreemptible bursts, competing links,
matrix work on fallback or stage-state lifetimes
that depend on dispatch require their own calendar
or conservative reservations.

**Granularity changes the C512 decision.**
In the [conditional replay inventory](ARCHITECTURE.md#a-conditional-narrow-slot-in-the-replay-budget)
5,955 narrow records leave 992 B for additional
state. One shared range descriptor that covers 32
simultaneously live work items can require widening
all 32 together. Their additional 5,120 B cannot
be reserved at that live count, even if every other
certificate succeeds. An alternate rule can instead
exclude those rows from replay and read the raw
backing. For 32 distinct C512 rows requiring separate
1024 B reads, this needs 32,768 B, or 1,024 slots on
a 32 B/tick DMA, after those reads are authorized and
before the shortcut needs them. Existing reads of
the same rows, if present, must be accounted for
once. This alternate route is feasible only if those
slots and their staging are available under the
common schedule. A later certificate can shorten the
window below 1,024 slots without changing the amount
of data or the correctness of the range test. In that
case the declared reroute cannot replace the memory
reservation. The archived graph does not supply a
measured range-failure envelope or certify such a
free DMA window.

## Trading an early route hint for retained options

Consider a phase in a mixed graph with $n$ equal
work items. Each item has two exact routes, for
example retaining a wider value or staging a raw
reload. Each route uses one unit of its own
reserved capacity before the relevant deadline.
Charge the units in advance against physical slots,
time windows and competing work. Assume no
per-item eligibility restrictions within a route.
Route reservations made before the decision cannot
be reassigned. Later background work forces a
residual capacity pair $(q_M(s),q_D(s))$ in scenario
$s$, where $M$ and $D$ name the two routes.
Every scenario has $q_M(s)+q_D(s)\ge n$ and
nonnegative capacities: with advance knowledge it
can serve every item. The scenario is fully
disclosed eventually, while any early decision
without a hint must use the same assignment in
all possible scenarios.

If up to $b$ items can remain unassigned until
disclosure, the exact minimum required staging in
items is
$$
b_* = \bigl[n-\min_s q_M(s)-\min_s q_D(s)\bigr]_+.
$$
Indeed, the committed items on each route must
fit its worst residual capacity separately. This
forces $n-b\le\min_s q_M(s)+\min_s q_D(s)$.
Conversely, commit $n-b$ items within those minima.
In each later scenario the residual capacities
still sum to at least $b$, so the deferred items
can be assigned within the revealed residuals.
This uses a staging representation that preserves
both options and has the service to deliver the
deferred items by the two destinations' deadlines.
If it consumes the same memory or transfer
capacity, include that consumption before
evaluating $q_M,q_D$. Merely increasing the
nominal number of buffers does not produce the
assumed capacities.

An early hint with a proved guarantee from
software or a producer may identify a subset of
scenarios, with no requirement to give the exact
scenario. Set $m=n-b$. The number $x$ of early
items committed to route $M$ must belong to the
integer interval
$$
J_s=\bigl[\max(0,m-q_D(s)),\ \min(m,q_M(s))\bigr].
$$
A hint value may stand for exactly those scenarios
sharing some feasible $x$ in their intervals. The
minimum hint alphabet is the minimum number of
integer points meeting all the intervals. It
equals the largest number of pairwise disjoint
intervals. To prove this, choose the smallest
remaining right endpoint as an assignment, delete
the intervals containing it, and repeat. The
intervals providing the selected endpoints are
disjoint, since every later interval avoids the
previous point and cannot end earlier. They force
at least that many hint values. This turns the
earlier [general covering problem](ARCHITECTURE.md#minimum-early-descriptor-for-a-family-of-width-assignments)
into a closed constructive calculation in the
two-route homogeneous case. It does not account
for acquiring the hint; its guarantee and arrival
time still have to be established.

For example, set $n=6$ and use the seven scenarios
$(q_M,q_D)=(6-k,k)$ for $k=0,\ldots,6$.
Every scenario is individually feasible and no positive
early commitment is robust without a hint. With
$b$ deferred items, fixing $x$ covers exactly
$b+1$ consecutive values of $k$, from $6-b-x$ to
$6-x$. Choosing intervals of consecutive $k$ therefore
gives the exact minimum of $\lceil7/(b+1)\rceil$
hint values. The trade includes three bits with no
staging, two bits with one staged item, one bit with
three staged items, or six staged items with no hint.
These service quotas are illustrative. In a physical
instance, an item is one preserved option, not an
unpriced summary of its data. A late observation that
arrives after its route's last useful service slot
cannot be substituted for an early hint.

### A short route hint can require more input observations

In the homogeneous two-route example, let $n$ source
flags be independent binary inputs and set the
scenario residuals to $(n-k,k)$, where $k$ is their
sum. A probe reads one flag, potentially chosen
after observing other flags. The hint is produced
after at most $q$ probes, can take at most $H$ values,
and must name an early assignment. There are $b$
deferred items out of $n$. The exact frontier is
$$
q\ge n-b,\qquad
H\ge\left\lceil\frac{q+1}{b-n+q+1}\right\rceil,
\qquad 0\le q,b\le n.
$$
This distinguishes the number of input observations
from the bits ultimately delivered to the dispatcher.

To see necessity, pad any adaptive probe tree that
stops early to one with exactly $q$ distinct probes
on every branch, keeping its original hint. With
independent flags, for every observed count $s$ from
zero to $q$ there is some leaf at that count. At
such a leaf the true total ranges over every
integer in $[s,s+n-q]$. As shown above, any one
early assignment covers a consecutive interval of
$b+1$ possible totals. It can therefore cover at
most $b-n+q+1$ distinct starting counts $s$.
Covering all $q+1$ starts proves the formula,
including the impossibility when $n-q>b$.

For sufficiency, read any fixed $q$ flags and use
their observed count. Feasible assignment intervals
start at every integer between 0 and $n-b$ and
have length $b$ in endpoint difference. Each such
interval covers a block of $b-n+q+1$ starting
counts, with the first block starting at zero
and the last ending at $q$. Cover the admissible
counts with as many complete blocks as possible,
anchoring the final block at $q$ if needed.
Return the corresponding early assignment. Thus
adaptive choice of which flag to probe cannot
improve this worst-case frontier. If the flags have
structural dependence, a restricted scenario set,
or an already-produced aggregate, the possible
count sets at a leaf change and this proof does
not impose the independent-flag bound.

For $n=6$ and $b=3$, a one-bit hint needs five
probes in the worst case. Three probes require
four hint values, and four probes require three.
If only four probe slots fit before commitment,
one can keep the three staged items and reserve a
two-bit interface, or keep the one-bit interface
and stage a fourth item. A verified aggregate produced
by the source in time could instead deliver the
one-bit threshold directly. Its acquisition still
needs the flags to become available, a reduction
and delivery service. The alternative saves traffic
at the decision interface, but its production deadline
is independent of the bit width.

To apply this comparison, reserve the final hint
transmission and dispatch before measuring the
available probe window. Charge the probes against
their real banks, time of release and shared ports.
If a local producer aggregates flags, replace the
individual probe count by its actual resource and
release certificate. A forecast that sometimes
guesses correctly substitutes neither for those
probes nor for a physically reserved deferred item.

## Wan: the cache hint and the last-reader window are different tests

The frozen [cache prediction](README.md#next-independent-test)
has two relevant records. The
[depth-hint holdout](https://github.com/Vokerlee/tensor-inference-experiments/blob/362b39767adda1a0f55d2cde86e07955769afe3a/reports/statistics/2026-12-20-wan-cache-phase-formats/README.md)
tests suffix precision at local, ReLU sum and ReLU
difference receivers. Its cache-depth bit arrives
in time even when latched at the first matrix output,
but the calibrated depth-aware tables violate the held
quality contract more often than the depth-blind
tables. It supplies neither exact raw lifetimes nor
a required cache publication boundary. That record
alone cannot confirm the frozen liveness prediction.

The companion
[exact window calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b55a487cc0b40f868fb1ab5cd72ddb32f588549/reports/statistics/2026-12-20-wan-window-reader-calendar/README.md)
identifies a conditional instance of the predicted
conflict. Frame zero of temporal Winograd is read
only by the plane combining frames zero and two.
Every reader of frame one also needs a frame that
has not arrived before the third admission. Their
BF16 values must therefore remain recoverable.
The archive allows a lossless packed replacement
or backing transfer; neither changes the declared
transformed arithmetic or vector receiver. It does
not match finite direct and Winograd accuracy
against a common final output. Compare the placement
routes within Winograd.

With 4,608 B per raw frame, a 1,024 B staging
reservation and a 12,288 B arena, the third raw
admission leaves $12{,}288-1{,}024-4{,}608=6{,}656$
B for the first two frames. Consequently packing
only one old frame needs that frame to be at most
2,048 B. The first two packed sizes in the six
captured spans all exceed 2,048 B. If both raw
frames are already resident, there is also only
2,048 B for the first out-of-place destination.
Thus any policy in this finite model keeping
the first three frames on chip through admission
must complete the frame-zero pack before frame one
arrives. No hint speed can move this commitment past
the second intake without another placement route.

At the 640-tick pitch and 128 B/tick local reads,
a frame-zero record of size $S_0$ uses
$4{,}608/128+S_0/32+9$ pack ticks, with archived
packed sizes aligned to 32 B. A certificate required
for the start of that pack must arrive by
$640-45-S_0/32$. For the 2,592 B records this is
tick 514, well after frame zero finishes arriving
at tick 144 and before frame one begins. The second
pack must finish before the third intake at tick
1,280, and it fits jointly with that intake exactly
when $S_0+S_1\le6{,}656$ B. This is a prefix
condition, not a sufficient test for the full
six-frame execution. The archived full run still
needs backing.

Extracting the six packed-size pairs and exact
completed calendars gives the following split.

| First two packed sizes, B | Prefix can retain the third intake on chip by packing both earlier frames | Best completed mixed schedule, ticks |
|---|---|---|
| 2,592 / 3,008, twice; 2,592 / 2,976 | Yes | 3,445 |
| 3,488 / 3,520; 3,712 / 3,744; 3,520 / 3,584 | No | 3,448 |

The dense-span optimum uses no pack, sends the third
frame to backing and completes in 3,448 ticks.
Its commands depend on frame shape and arrival but
not packed extents, so the very same static schedule
also works for the three smaller spans. The exact
per-span search lower-bounds the worst common time
by 3,448. Therefore **no selector over this tested
placement menu can improve the worst-span deadline
on the six captures**, even if it learns every
packed size ahead of time. A selector could still
reduce individual times or traffic on some spans;
that is a different objective. A size observation
after the second intake cannot make the out-of-place
two-pack prefix available. An in-place exact codec,
subframe service or a different backing interface
changes the test.

The outcome separates sufficient information for a
numeric format from information for a physical
placement. One archive supplies finite receiver
decisions without the ownership calendar. The other
supplies a last-reader and placement obstruction,
with an exact static control rejecting a guaranteed
deadline gain from a selector in the tested class.
Neither is a native hardware time measurement.

### The terminal reader sets the paid crossover in Wan

Changing the first two frame packs can remove an
early capacity conflict without improving the worst
finish. In the archived continuous-intake calendar,
frame five arrives atomically at the end of tick
3,344, and the last Winograd plane needs frames three
and five. Under the unchanged serial model its
mandatory tail is two local frame reads, 27 plane
ticks, one inverse tick and four RMSNorm ticks.
The raw read takes 36 ticks. A packed frame of
extent $S$ takes $\lceil S/128\rceil+d$ ticks with
decoder cost $d$. Backing only adds traffic before
the same read. Packing frame five after its raw
arrival costs at least its full raw read, so cannot
accelerate the mandatory tail. These statements
allow arbitrary earlier placement but keep the
atomic final landing, the same plane granularity and
the stated representation menu.

With the archived $d=9$, the held dense cases have
frame-three extents 3,648, 3,744 and 3,520 B.
Every packed read costs at least 37 ticks. The
fastest tail in those cases is therefore raw:
$3{,}344+36+36+27+1+4=3{,}448$. The terminal
bound matches the fixed static control independently
of how efficiently the first two frames were packed.
This rules out a strict worst-finish gain from
early packet compaction alone. It leaves open
earlier publication of matched final portions,
a different terminal representation or better decode
service, subject to their own costs.

There is a constructive codec target under the
same exact Winograd order and raw ingress calendar.
Keep the static backing strategy for frame two
and preserve its schedule through tick 2,417,
when it has completed the first tile's vector
receivers. Pack frame three during the gap before
frame four starts arriving at tick 2,560.
There are 143 free serial slots. The archived live
peak at the preceding receiver was 6,144 B, so
even reserving an additional 3,744 B there stays
within 12 KiB. If the exact pack finishes in
at most 143 ticks and decoding costs at most
five ticks, every captured frame-three packed
read now takes at most 35 ticks. The old
post-intake schedule remains feasible: each
modified read is shorter, its retained source
is smaller, and all other commands can keep their
old times. Advance the final plane and its two
successors by at least one tick. This gives
worst completion at most 3,447 in the model,
using the same early backing placement and no
per-input mode hint. The final raw ingress,
persistent output contract and outstanding
reader dependencies are unchanged.

For the largest extent, the original pack
inventory is $36+117+9=162$ ticks. A write
service of 40 B/tick for that pack and the
same raw read and encoder work gives
$36+\lceil3{,}744/40\rceil+9=139$ ticks,
which crosses the first threshold. The five-tick
decode target is separate and must also fit.
The additional codec service is a real requirement
for the substitution. A true device claim needs
the supported granularity, buffer and port timing,
and the cost of the new encoder/decoder.
The archive verifies the baseline but does not
record this faster codec implementation.

### A static terminal stream with independent landing banks

A larger improvement is possible without changing
the exact representation. Start from the common
3,448-tick Wan calendar above, which backs frame
two and completes the earlier inverse and vector
work through tick 3,152. Keep the final 4,608 B
input burst unchanged, from 3,200 to 3,344, at
32 B/tick. Publish three contiguous 1,536 B
portions at ticks 3,248, 3,296 and 3,344. Allow
the consumer to read an already published portion
while ingress writes the next portion in a
different bank. Process only the terminal Winograd
plane this way. The other schedule and its
arithmetic remain unchanged.

This is a fixed-address layout in the modeled arena.
Use two 4,608 B frame slots. The first is used by
frames zero and three, the other by frames one,
four and five. The static last reads in the
[recorded calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/2b55a487cc0b40f868fb1ab5cd72ddb32f588549/reports/statistics/2026-12-20-wan-window-reader-calendar/README.md)
free these slots in that order. Split the second
slot across three independently accessible banks
with 1,536 B per portion. The raw landing writes
only its current portion. The terminal reader
accesses the previous portion and the corresponding
data from frame three, using the existing modeled
read rate of 128 B/tick. Other reads and writes
within this terminal dispatch can be serialized
as in the service ledger. Reserve 1,024 B of
scratch and four 512 B result words outside
the frame slots, totaling 12,288 B. In the static
order, producing a fourth plane result never
requires a fifth slot: the inverse already retired
one of the earlier plane words before that
production. The terminal partial reuses one
slot until the last dispatch ends.

The [archived split arithmetic recipe](https://github.com/Vokerlee/tensor-inference-experiments/blob/7329297d78bef6e9f6f92e6c71873a45a713abb4/reports/statistics/2026-12-20-wan-subframe-last-read/README.md)
permits these dispatch boundaries if the FP32 prefix
is restored and continued in the same order. Charge
24 source-read ticks and nine matrix/transform
ticks per portion. Each dispatch writes its
512 B result, and the second and third also
reload the previous partial at 256 B/tick.
Thus the three durations are 35, 37 and 37 ticks.
The first two fit under the following two ingress
windows of 48 ticks. The last finishes at 3,381.
The common inverse then reads two 512 B parents,
performs one tick of work and writes one result,
taking seven ticks. RMSNorm reads that result
and performs four ticks of work, taking six ticks
in total. The terminal receiver finishes at
**3,394**. Applying those same result and receiver
charges to the unchanged whole-frame tail gives
**3,458**. Both keep every earlier charge from the
shared archive; the added terminal accounting is
matched on the two paths. The two discontinuities
pay 2,048 additional FP32 feedback bytes.

The architecture requirement is narrower than
a generally faster input link or a new format.
It is publication of a completed portion and
independent service of a subsequent write and
the previous read; the vector consumers need
no new hint. A single-frame-granularity
publication rule or a serial ingress/read port
makes the first two 48-tick opportunities
unusable. A port-rate increase without letting
those reads occur before the final publication
does not give the same witness. This 64-tick
improvement is a conditional fully priced
terminal schedule in the model. Bank selection,
their actual timing, and weight-programming
overlap remain implementation requirements.

### What fragment visibility is worth at a fixed deadline

For a fixed-order contraction, let $r_i$ be the
observable release time of the matched operands
for fragment $i$, and $p_i$ its charged service
on the serial execution chain. Include any
materialization and restoration of exact continuation
state. Assume publication proceeds on independent
resources or is already priced in $r_i$. Any other
predecessor affecting a fragment also belongs in
its release time. If the final reader tail is $v$,
the earliest finish is
$$
T=v+\max_{1\le i\le m}\left(r_i+\sum_{j=i}^m p_j\right).
$$
Induction on $t_i=\max(t_{i-1},r_i)+p_i$ proves
attainment because there is one execution chain.
In particular, a new command boundary with extra
costs $c_i$ is worthwhile for deadline $D$ precisely
when those costs fit the slack of **every suffix**:
$\sum_{j=i}^m c_j\le D-v-r_i-\sum_{j=i}^m p_j$.
This is the fixed-order service test specialized
to a prefix that can be continued exactly. An
atomic load can make all $r_i$ equal to the last
byte's arrival even with idle compute and independent
banks. Conversely a visible fragment cannot help
if those operands cannot read while ingress is busy.

In the Wan terminal calendar, two-fragment static
dispatch gives an intermediate cost point. Merging
the first two portions releases its 68-slot
dispatch at 3,296. The third fragment starts at
3,364, finishes its 37 slots at 3,401 and enters
the same 13-slot tail. The overall finish is
3,414. Splitting after the first portion instead
leaves a 70-slot final dispatch starting at 3,344
and finishes at 3,427. Both use a single FP32
handoff between dispatches and charge 1,024
extra result bytes versus one whole dispatch.
With three fragments, the finish is 3,394 and
the extra result traffic is 2,048 B. The unsplit
control finishes at 3,458. These are all the
contiguous partitions of three portions. Thus
a 3,420 deadline needs only a two-fragment
interface in this class, and a 3,400 deadline
needs three fragments. At deadline 3,400, an
equal further serial cost per fragment can be
at most six slots; for a deadline of 3,457
that cost can be at most 29 slots. The actual
command and port events can consume nonuniform
slack and should be tested separately.

## Gemmini provides a compiler control for fragment publication

The pinned
[Gemmini ISA](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#memory-addressing-scheme)
makes a programmable compiler-only control plausible.
It exposes dimensions and a local address for each
`mvin`, separate load and execute controllers, and
accumulator addresses with explicit accumulation and
full-width reads. In the
[load implementation](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/LoadController.scala#L80-L115),
the tracker counts the bytes of a command and reports
its completion by command ID. The
[reservation station](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/ReservationStation.scala#L385-L389)
records execute hazards against overlapping older
load address ranges, then
[clears them on load completion](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/src/main/scala/gemmini/ReservationStation.scala#L577-L589).
In that command path, an execute command overlapping
a still-pending move-in does not obtain a separate
dependency release for just the portion it needs.
Separate shorter move-ins can expose distinct
completion events and avoid dependencies on
disjoint later loads.

Therefore the appropriate first control is to
split the existing move-in and exact continuation
commands and allocate their addresses to avoid
crossing hazards, rather than adding a readiness
mechanism solely because whole commands wait.
One shared DMA and finite queue space can still
prevent short commands from sustaining the original
burst. A further hardware publication mechanism is
relevant only if it preserves that burst and fits
the deadline when existing command granularity or
overhead cannot. The cited interface establishes
the allowed address and dependency controls. It
does not establish the BF16/FP32 sequence required
by the Wan witness, the modeled bank bandwidths,
or realized overlap for those particular dimensions.

### When splitting DMA commands cannot replace early visibility

Keep the finite arithmetic, banks and total ingress
bytes fixed. In the static command-split control,
assume that each boundary between move-ins introduces
$g\ge0$ uncovered ticks on the serial producer. This
is the increment after queueing and overlap, not the
nominal latency of an instruction. Charge an additional
$h\ge0$ serial ticks for each compute fragment, beyond
its already accounted feedback and arithmetic.
For the three-fragment Wan path, the earliest operand
releases become $3{,}248$, $3{,}296+g$ and
$3{,}344+2g$. The original first-command setup is
common and not added again. The matched receiver
finish is then
$$
T_{\rm commands}
=\max(3{,}370+3h,\ 3{,}383+g+2h,\ 3{,}394+2g+h).
$$
A deadline of 3,400 requires exactly $2g+h\le6$.
The other two suffix inequalities follow from this
one for $g,h\ge0$. The one- and two-command partitions
already miss this deadline at zero overhead, so there
is no better static command partition in this class.

If internal publication preserves the one-command
burst and every fragment signal has delay $s\ge0$,
the same ledger gives
$$
T_{\rm progress}=s+
  \max(3{,}370+3h,\ 3{,}383+2h,\ 3{,}394+h).
$$
Here the 3,400 deadline requires exactly $s+h\le6$.
Thus, within the class, internal publication supports
a strictly larger set of devices when
$s+h\le6<2g+h$. If existing split commands have
$g=0$, a progress signal with the same execution
cost cannot beat their feasibility. Conversely, when
the execution overhead alone exceeds six ticks,
faster publication is insufficient. A device
measurement must distinguish the uncovered producer
gap from execution and feedback overhead before
testing this mechanism.

A looser deadline admits different partitions.
With the two-command split after portion two,
the suffix finish is
$\max(3{,}414+2h,\ 3{,}394+g+h)$, so deadline
3,420 holds when $2h\le6$ and $g+h\le26$.
The split after portion one misses that deadline
even at zero overhead. Three commands remain a
competing static option, governed by the first
formula. This explains why a conclusion drawn at
one deadline cannot be reused at another by
comparing total work alone.

**Static partition control for a longer chain.**
For $N$ ordered pieces with common producer
publication times $r_j$ before gap charges, suppose
a command covers a contiguous block $i+1,\ldots,j$.
The one-parameter producer gap model releases block
$k$ at $r_j+(k-1)g$. Let $p(i,j)$ be the priced
execution of that block, including exact state
continuation and command service. A block excluded
by its own state or placement contract is assigned
infinite service. If admissibility depends only on
these block bounds, the earliest finish of the first
$j$ pieces with $k$ commands is
$$
F(j,k)=\min_{0\le i<j}
 \bigl(\max(F(i,k-1),r_j+(k-1)g)+p(i,j)\bigr).
$$
Use $F(0,0)=0$ and infeasible boundary states
elsewhere. The recurrence follows by choosing the
last block and using monotonicity in the previous
finish. Minimizing $F(N,k)$ over $k$ and adding
the final tail prices the best static split in
$O(N^3)$ time with precomputed block costs,
without enumerating partitions. If allocations,
producer gaps or resident weights depend on past
block choices outside this state, extend the state
or keep a separate joint calendar. The recurrence
does not make the split physically free.

## When a GEMM guard pays for exposing a partial sum

A [whole-tile certificate](COMPOSITION.md#when-a-matrix-prefix-can-retire-a-full-relu-tile)
changes issued work only if its result precedes the
commitment of that work. Compare against the fastest
allowed fixed plan at the same numerical contract and
storage limits. In a serial cut model, write \(T(x)\)
for that baseline's completion on input \(x\).
The guarded plan pays \(g(x)\ge 0\) extra ticks on the
path even on a refusal. This includes any forced
partition, publication, fence, readout and fixed
zero-result handling beyond the baseline. On a certified
input it avoids \(s(x)\ge0\) ticks of baseline work, net
of success-specific costs. On refusal it additionally
pays \(r(x)\ge0\) ticks for continuation, such as a
reload or refill. For a certificate event \(C\), its
completion is
\[
  T(x)+g(x)+\mathbf{1}_{x\notin C}r(x)
        -\mathbf{1}_{x\in C}s(x).
\]
Costs here are exposed critical-path service. If
jobs overlap or unrelated work can issue while waiting,
a complete calendar must first establish these
increments, and skipped traffic needs its own accounting.

For a deadline \(D\), every refused input must have
slack \(D-T(x)\ge g(x)+r(x)\). In particular, if a
single refused input already saturates the deadline,
improvement elsewhere does not make this guard legal.
For a fixed distribution and finite costs, mean
completion improves exactly when
\(\mathbb E[\mathbf{1}_C s]>
\mathbb E[g+\mathbf{1}_{C^c}r]\).
For fixed costs and \(s+r>0\), the necessary and
sufficient mean threshold is
\(\Pr(C)>(g+r)/(s+r)\). This is a rate for complete
certified tiles under a particular placement. Multiplying
scalar zero frequency by nominal matrix service does
not estimate either side of the inequality. A suffix
legally omitted for all inputs can be omitted by the
fixed control; only input-varying obligations remain
available to this comparison.

The [pinned Gemmini ISA](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#memory-addressing-scheme)
makes a software control expressible: one command can
leave an accumulated partial result and a full-width
accumulator read avoids output scaling and activation.
Using the documented [move-out interface](https://github.com/ucb-bar/gemmini/blob/27e74cd9b676e24a904fd876fd841a81a9c9f429/README.md#data-movement)
for a host decision sends the partial state to shared
memory before the host may decide whether to enqueue
the continuation. An already committed loop's matrix
tail is outside that software decision. A full export
of one logical N128 row with four-byte accumulators
has 512 B of payload, and 128 such rows have 64 KiB.
These are raw payload sizes, not a claim about a
native Gemmini tile or link rate. A fixed split that
keeps the accumulator local is an additional comparison;
its placement savings are not due to the guard.

A narrower local interface could reduce a preactivation
bound to a Boolean before export. It still needs
visibility of the live partial operands, a legal time to
sample them, and a place to hold any refused state.
Its lower external traffic does not imply a lower
accumulator-port requirement. If a hardware unit
publishes only final results and permits no partial
split with kept state, dropping the tail using the
partial-sum certificate is impossible on that interface.
A final zero-output encoding may still remove an
output write if downstream readers accept its tag,
but every suffix issue has already happened.

The [Wan prefix disclosure replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e44fd29129970875ceaab98cb053e8989cfc0ff/reports/statistics/2026-12-20-wan-causal-prefix/README.md)
prices 128 exposed FP32 sums under a separate
receiver contract. Waiting for the late export reduces
the oracle's summed improvement over the best fixed
reference from 42 ticks to eight. The exported sums
did not change the tested certified choice. That
archive supports the relevance of the refusal and
delay costs. It supplies neither ReLU tile frequency
nor calibrated Gemmini timing.

## When a direct corner and a Winograd tail are jointly worthwhile

Use the [spatial plane dependencies](COMPOSITION.md#partial-winograd-publication-and-its-continuation-state)
and the [finite-width comparison](COMPOSITION.md#finite-width-cost-of-streaming-the-partial-inverse).
In a tile with two input release waves, the
first \(3\times3\) patch is ready at \(r_0\) and
the remaining sources are ready at \(r_1\ge r_0\).
Both a first-corner deadline and a full-output deadline
must hold. Use a single serial issue resource and
count all input, transformation, weight and feedback
service that is not already overlapped or reserved
elsewhere. For a route let \(E\) be service to
produce the corner, \(P\) the other service
enabled by the first patch, and \(F\) the remaining
service. For fixed feasible preparation choices
the earliest pair of completion times is
\[
  t_{\rm corner}=r_0+E,\qquad
  t_{\rm full}=\max(r_1,r_0+E+P)+F.
\]
Running the corner first loses no final throughput
in this serial model because the early work is all
available at \(r_0\), and the later work cannot
start before \(r_1\). Intermediate storage and
external port service must also permit that order.

For pure phased Winograd, nine matrix planes serve
the corner and seven need the later sources.
A hybrid executes the corner directly; among the
fifteen planes required for the other three outputs,
eight can run during the gap and seven need the
later sources. Those eight are an additional early
cost. Since they can be paid while waiting for the
next patch, comparison using only total issue counts
misses a possible two-deadline benefit. However,
the strongest direct reference also prepares partial
sums for the other corners during the gap. It can
use six already available taps for each adjacent
corner and four for the diagonal corner. This is
legal under exact integer accumulation with
permitted issue partition and matched storage.

For a concrete analytic comparison take \(C=64\),
\(K_{\rm direct}=256\), \(K_{\rm transformed}=128\)
and equal issue time units. The direct corner
costs three issues. The nine-plane corner costs
nine. The hybrid needs up to eight more transformed
issues before the next release and seven after it.
With enough early slack, an optimally split direct
reference needs just four *late* issues: one per
adjacent output and two for the diagonal. If each
split output pays additional exposed late service
\(f\ge0\) in the same units, the optimal direct
tail within the stated partition model is exactly
\[
  F_{\rm direct}=2\min(3,1+f)+\min(3,2+f).
\]
The alternatives per output are the three-issue
unsplit convolution or its least late work with
a split. Additional partitions cannot reduce the
late issue count, and do not remove the required
first continuation in this model. Early slack and
capacity must permit the chosen splits.

Write \(\gamma\ge0\) for exposed late hybrid
overhead beyond the seven issues. When early
slack hides its preparation **including** transforms
and other exposed early service, a hybrid-only
region within the three route families is
\[
 t_{\rm corner,hybrid}\le D_0<t_{\rm corner,Winograd},
 \qquad
 r_1+7+\gamma\le D_1<r_1+F_{\rm direct}.
\]
At \(f=0\), the hybrid has no such region.
Even for \(f\le1\) the direct optimum has
\(F_{\rm direct}\le7\), so positive hybrid
overhead cannot produce it. For \(f\ge2\) and
\(\gamma<2\), the final interval is nonempty
if the early inequalities can also be met.
All of this compares fixed compilations; a
runtime mode would need real variation in readiness
or service that changes the preferred feasible route.

The [Wan terminal control](#what-fragment-visibility-is-worth-at-a-fixed-deadline)
already charges 1,024 B of FP32 feedback at one
partition and 2,048 B at two under its distinct
temporal geometry. It shows why \(f\) must be
measured or bounded after overlap, rather than
assuming either free feedback or its full raw
transfer latency. It does not show that the
spatial hybrid meets the required deadlines.
An initial test should establish the exposed
direct feedback, the latest preparation arrival
and the actual late hybrid overhead at equal
bank and accumulator capacity. If direct can
accumulate the earlier taps in place with
essentially no exposed cost, this particular
hybrid rationale is ruled out.

## When a convolution lowering removes source-bank reads

On one interior spatial \(F(2\times2,3\times3)\)
tile of a generic filter, both direct convolution
and exact Winograd depend on the same \(4\times4\)
source patch in each input channel. Given independent
uncached words and no upstream encoding, a raw word
interface must observe those 16 words. Explicit
im2col contains 36 word occurrences for four output
windows, but an implicit direct lowering can
read each source once if it can retain and fan
out the value to every use. The first corner
requires nine source words under either lowering,
and the remaining outputs expose seven additional
distinct words. These are counts at the raw bank
boundary, not counts of matrix feed words or
inverse-transform operations. A transform cannot
reduce the raw distinct-word requirement simply
by reducing matrix product count.

A compilation can derive service windows from the
reader graph, the current source ownership and
the permitted staging lifetime. For one address,
give each use an interval of acceptable raw read
times. A single read can serve a set of uses if
their intervals intersect and the value can stay
accessible until each use. With no cross-address
port or staging limit, the minimum reads for the
address is the minimum number of points hitting
all its intervals. Greedy choice of the earliest
remaining right endpoint is optimal: every
solution needs a point for that interval, and
replacing that point with its right endpoint
keeps it in every interval it formerly hit.
Iterating gives matching disjoint witness
intervals. Disjoint ownership intervals can
therefore force repeated reads even when the
numerical source word is the same.

For a fixed choice of the coalesced requests,
give each request its common feasible read
window and a fixed bank. Assume a unit bank
service per request, independent banks, and
erase slots reserved for writes or other
mandatory work. There is a feasible read
assignment exactly when, in each bank,
every interval contains at least as many free
slots as there are read windows wholly inside
it. Necessity follows by counting. For
sufficiency, the interval condition implies
Hall's matching condition between requests and
free slots. For any subset of requests,
decompose the union of their original intervals
into disjoint interval components. Every
request's window belongs to one component,
and the interval condition supplies enough
free slots in each. The union of these free
slots is the subset's set of possible matches.
The result holds for fixed packets that use
only one bank slot and do not have a
simultaneous multi-bank requirement.

Some lowering choices trade the independent
minimum-read count for allocatable windows or
queue space. One should first compile source
identity and feasible coalescing, then account
for bank conflicts, and finally for simultaneous
assembly and matrix publication. The two
bounds should not be combined into an
attainment claim without checking these joint
constraints. For example, a single bank
reserved by ingress at a mandatory early read
slot can defeat a plan with the optimal total
read count. A different layout or earlier
staging could repair it; skipping unrelated
later reads cannot repair that missed deadline.

The
[Wan gather and grant replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
prices 32 B writes on one of four read-bank
groups and a logical 128 B gather. Depth zero
blocks source reads during ingress. A reservoir
of one or two beats makes other bank slots
usable but must retain incomplete assembled
arguments. Continuous temporal Winograd requires
two beats for the reduced-budget witness;
paced direct needs one, and splitting the
competing grant does not improve the matched
outcomes in that replay. These are calendar
and assembly effects. They do not establish
a lower count of unique raw source words in
one convolution lowering than the other.

## Exactly pricing word-pool and whole-packet assembly

Fix each primary input word's read bank, release
interval, and the issue time of the packet that
consumes it. A read occupies one free bank slot,
writes are fixed exclusions, and all words have
equal size. Staging retains only the words already
read until their fixed consumption times. Any
requirements of later gather and issue that cannot
overlap this stage must already appear in the read
windows. These are the fixed-unit requests of the
[bank-window criterion](#when-a-convolution-lowering-removes-source-bank-reads).

For each bank scan free slots backward and put in
each slot the eligible as-yet-unassigned read with
**latest release**. Fix an arbitrary deterministic
tie-break. If the read windows are feasible,
this algorithm succeeds and minimizes staged
words at every time. To see the claim, start from
any feasible assignment and fix slots in the
algorithm's reverse order. At slot \(t\), the
chosen read was already in an earlier slot \(s\)
unless it is in \(t\) itself. If \(t\) contains
another read, exchange them. The displaced read
has release at most the chosen read's release,
which is at most \(s\), and its deadline is at
least \(t\). If \(t\) was empty, move the chosen
read from \(s\) to \(t\). Each step either keeps
the occupied slots or shifts a read later;
it never increases cumulative reads at any
earlier cut. Consumption counts at these cuts
are fixed, so the resulting staged-word profile
is pointwise minimal across the feasible schedules.
This statement also handles equal-width bank groups
whose free slots are staggered by ingress.

When the first word reserves a **whole packet
slot**, two equally good word-pool schedules
can require different slot counts. Let packets
\(A,B,C\) each have two words. Before its
consumption at the end of tick one, \(A\) reads
both words in two independent banks at tick
one. In a third bank, \(B\) reads one word at
tick zero and its second word can use tick one
or three. \(C\)'s first word can use the other
one of ticks one and three; its second word is
fixed at tick four. Consume \(B\) after reads at
tick three and \(C\) after reads at tick four.
Both placements have the same read and consume
counts at every tick. Putting \(C\)'s first word
at tick one opens three packet reservations;
putting \(B\)'s second word there opens only
two. Count live reservations after reads and
before same-tick consumption in both cases.

For interchangeable slots of fixed size, a precise
feasibility test uses a candidate reservation
start \(s_p\) for each packet \(p\) and the fixed
end of its consumption. Restrict its word releases
to at least \(s_p\). Require the resulting
read windows to satisfy the independent
bank-interval tests, and at every event require
at most \(Q\) simultaneous packet intervals.
These conditions are necessary for the actual
reservation starts of any legal schedule.
They also suffice: assign bank reads by the
interval criterion and allocate interchangeable
slots to the proposed lifetimes using an
available slot at each start. The convention for
coincident release and reservation must match
the hardware. If reserving earlier than first
read is unnecessary, choose the actual first
read in the witness. Optimizing over start
vectors can require search. The pointwise
word result gives a lower bound, not an
optimizer for that slot problem.

In the
[Wan gather replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
one and two beats reserve 128 and 256 B in
the arena from the start. An abstract word
pool can occupy fewer resident bytes and
would not be a matched control for those
reservations. The comparison above tells a
compiler which of the two models it may use.
Neither the exchange proof nor the fixed
reservation test applies directly when
dispatch times, bank assignment or available
slots depend on the very staging choices
being optimized.

## When a smaller assembly pool can issue a full argument

A byte-capacity witness for
[pooled assembly](#exactly-pricing-word-pool-and-whole-packet-assembly)
does not establish the rate at which an assembled
argument can leave the pool. At a fixed issue
cycle, let \(P\) be the distinct resident words
the array must read in parallel. Suppose every
word is stored once at a fixed bank, and every
bank supplies one word in that cycle. Make a
conflict graph on resident words, with an edge
between two words that occur in a common issue
set. In the absence of other bank users, a
single-copy placement serves every declared
issue in one cycle exactly when the placements
properly color that graph. For a known issue
that coincides with mandatory writes, also
exclude the unavailable banks from the
placements serving that issue. If concurrency
includes multiple packets, their joint reads
determine the set; count repeated requests
separately where the device cannot broadcast.

Three issue sets \(\{a,b\},\{b,c\},\{a,c\}\)
have width two and only three retained words.
Nevertheless no two-bank single-copy placement
can produce all three arguments in one cycle.
The three words have pairwise conflicting read
requirements. A third bank suffices, as does a
second copy of one word: put \(b\) and \(c\) in
different banks and make \(a\) available on both.
That extra write and retained word are part
of the comparison. A move or compaction before
a later issue has its own readiness and bank
service costs.

With a prescribed set of copies, an individual
argument has a simple exact check. Match the
requested words to eligible banks containing
their copies, with one slot per available
bank read port. Every subset of requests must
have at least as many eligible slots as requests.
This follows from bipartite matching and is also
sufficient for that issue. It does not select the
copies or schedule their writes. Bank assignment,
copy placement and the previously derived
read-window checks must therefore be solved on
the same physical layout. It is unsafe to take
the minimum resident bytes from one assignment
and the peak issue rate from another.

For a proposed faster matrix engine, let \(\lambda\)
be completed logical arguments per producer tick
under a declared periodic schedule. A necessary
rate bound is
\[
  \lambda\le
  \min\left(
    \min_{b:n_b>0}\mu_b/n_b,\,
    P_{\rm in}/p_{\rm in},\,
    P_{\rm out}/p_{\rm out}
  \right).
\]
Here \(\mu_b\) is the bank's available word
service per tick, \(n_b\) its mean word service
per argument including charged copies when
they use that port, \(P_{\rm in},P_{\rm out}\)
are interface byte rates, and \(p_{\rm in},p_{\rm out}\)
are bytes per logical argument on those interfaces.
Omit a term when its argument traffic is zero.
Distinct clock domains are expressed in the same
time units. Use the actual number of returned
vectors after local accumulation or inverse
transforms. A 128-element FP32 output vector
has 512 B, irrespective of how small the input
operands are. None of these average rates
guarantees individual issue deadlines.

The
[Wan gather comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
fixes segmented source bank service rather than
offering an arbitrary pool-to-array crossbar.
Its faster configurations rely on parking
partial arguments while other banks are busy.
It does not establish a feasible placement,
mapping bandwidth or broadcast facility for a
pooled replacement. A compiler can first try the
conflict test for a fixed declared issue set
before proposing replication, another port,
or an engine with a higher raw clock.

## Which sliding-window bank layouts can be shared

For a fixed family of all spatial translates of
a rectangular \(H\times W\) raw footprint
with \(C\) simultaneous channels per position,
the exact minimum in the single-copy, one-word
read per bank model is \(HWC\) banks. Each
footprint is a simultaneous read clique, giving
the lower bound. Assign bank by the triple
\((i\bmod H,j\bmod W,c)\) at position \((i,j)\)
and channel \(c\); all words within every
rectangle then occupy distinct banks.
If \(u\) horizontally adjacent stride-one
output windows of a \(k_h\times k_w\) filter
must share a source read and the issue path
can broadcast overlaps, their union is the
rectangle \(k_h\times(k_w+u-1)\).
Thus this ideal raw-side model needs exactly
\(k_h(k_w+u-1)C\) banks for that union,
rather than one separate read per window
occurrence. For positive stride \(s\le k_w\)
between neighboring outputs, replace \(u-1\)
by \((u-1)s\). Gaps, boundaries, separately
reserved bank writes and lack of broadcast
require their own issue constraints.

Supporting several families with one mapping
can cost more than the maximum of their
separate minima. Consider all translates of
\(1\times4\), \(4\times1\) and \(2\times2\)
footprints on a single-channel grid. Each
family by itself needs four banks. If there
are only four common banks, each horizontal
pair in consecutive rows must be colored
by complementary two-element sets, by the
\(2\times2\) requirement. The pair-set at
row \(i+2\) must therefore equal that at
row \(i\). At an interior column intersect
the pair-set to its left with the one to
its right. The intersection identifies its
unique bank because any horizontal four
has distinct banks. Rows \(i\) and \(i+2\)
then agree at that column, which violates
the vertical four. Five banks suffice:
use \((i+2j)\bmod 5\). In each of the
three footprint shapes its four residues
are distinct. Hence the optimum is five.
The counterexample concerns unchanged
live addresses across route choices.
A remap, extra read cycle, replication
or mode-specific materialization changes
the physical comparison.

A residue layout also has a wrap condition.
If one logical coordinate is reduced modulo
the ring length \(R\) to produce a physical
offset, and that offset alone determines
its bank, a logical bank pattern of period
\(H\) can agree with the physical pattern
on all generations only if it repeats after
\(R\). For the coordinate-residue layout
this means \(H\) divides \(R\) on that axis.
The five-bank affine example likewise
requires a multiple of five along a
wrapped axis if the offset alone determines
the bank. Otherwise the design must allow
bank phases tied to the generation or
change the padding/layout. This is a
condition on the prescribed addressing
scheme, not a universal capacity limit
for cyclic buffers.

The result gives an exact compiler screen
for regular packet shapes before proposing
a second port. For instance, an ideal
three-by-three single-channel source read
covering two horizontally adjacent
outputs uses twelve raw bank reads with
broadcast, while independent window
reads use eighteen. It does not imply
two matrix argument issues in one cycle:
the [pool-to-array rate and bank tests](#when-a-smaller-assembly-pool-can-issue-a-full-argument)
still apply to assembled argument
width, destination capacity and return
traffic. The
[Wan gather comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
uses model-specific four-group port
service rather than the translated
spatial layouts above.

## When a late route choice forces source relocation

Layouts that are cheap for each route individually
need not share a feasible written prefix. For route
\(m\) let \(\mathcal L_m\) be its permitted
single-copy bank assignments under its synchronous
read sets. Assume every live word can change bank
only by a paid relocated or duplicated word, and
that fixed physical bank labels are not themselves
changed by a free crossbar. For initial placement
\(z\), the necessary number of word relocations
for route \(m\) is the Hamming distance
\(d(z,\mathcal L_m)\). This is an equality
for final assignment changes with unconstrained
temporary storage and transfers. Actual swaps,
capacities and write/read timing can cost more.

For two modes, let \(\Delta=d(\mathcal L_1,\mathcal
L_2)\) be the minimum distance between valid
layouts. If the initial map can be any assignment,
and every live word has the same move cost, the
minimax number of required final assignment changes
is \(\lceil\Delta/2\rceil\). The lower bound
is the triangle inequality applied to nearest
valid layouts in the two modes. The upper bound
takes a nearest pair and puts the initial bank
of half its differing positions in each layout.
This need not be a feasible intermediate layout
when there are capacity limits or an earlier
reader. If the initial map must serve mode one
before the disclosure, the corresponding minimax
distance is \(\Delta\). This is the distance
to valid endpoint assignments, not a time bound
for an in-place permutation.

In the
[translated shape witness](#which-sliding-window-bank-layouts-can-be-shared),
mode one requires the horizontal and vertical
four-word footprints, while mode two requires
the square \(2\times2\) footprints. Four banks
suffice for either when the route is known
before placement: use \((i+j)\bmod4\) for
mode one and the two parities of \((i,j)\) for
mode two. On any fully live \(4\times4\) block,
no four-bank layout serves both. Now take \(J\)
disjoint such blocks, with one common route
choice across them after the last compulsory
source write. Whatever the initial layout, each
block conflicts with at least one mode. At least
\(\lceil J/2\rceil\) blocks therefore conflict
with some common mode, requiring at least that
many relocated words or new physical copies.
With copies already installed in at most \(R\)
blocks, the same count applies to the remaining
\(J-R\) blocks. Their extra writes and residence
are paid before disclosure. Five banks can serve
both mode families with the common static layout
of the witness. The two-bank example's
read-matching control still applies if using
prescribed duplicates instead of relocation.

If the available port has fewer eligible write
slots than the lower bound between disclosure
and these readers, four banks with late selection
cannot satisfy both histories. On a bank where
the original value is not already available
to the copy engine, any required read is
additional traffic. The lower bound uses
worst-case deadlines and survives unused slots
elsewhere that the moved data cannot reach.
The options are an earlier single mode bit,
a layout prepared for both routes with more
physical resources, or a more tolerant schedule.
This attaches an architectural consequence to
a causality assumption without assuming that
particular convolution mappings or the actual
accelerator realize these mode shapes.

## How much early route information a common layout needs

Fix a physical resource budget and exclude relocation
after materialization for this comparison. For each
potential route \(m\), let \(\mathcal L_m\) be
its set of valid initial layouts at the matched
numerical contract, reader deadlines and port
budget. A set of modes may share one early
message exactly when its layout sets have
nonempty intersection. Treat the minimally
incompatible subsets as hyperedges on the mode
set \(\mathcal M\). If the encoder knows the
route before those layouts are written, the
minimum number of distinct early messages is
the chromatic number of this hypergraph
in the convention that no hyperedge may
be monochromatic. Each message selects one
layout for all modes assigned that message.
Conversely, color classes admit a shared layout,
so choosing it for the class constructs the
abstract code. A singleton incompatibility
means the resource budget fails for that
route even with full knowledge. The bit
width is the ceiling of the base-two logarithm
of this minimum, excluding the service of
computing, exposing and acting on the message.

If the early producer observes \(o\) rather
than the route, define \(M(o)\) to be all
modes compatible with that observation. An
incompatible \(M(o)\) makes even an unbounded
message computed from \(o\) insufficient.
Otherwise apply the same coloring test to
observation classes, making a subset of
classes incompatible if their union of modes
has no common layout. Thus a small abstract
mode message is useful only when the hardware
can actually distinguish the required classes
before writing.

For read-bank assignment with two
single-read banks, group \(S\) is compatible
when the union of its conflict graphs is
bipartite. Compatibility has no universal
small-subset witness. For each desired
minimal incompatible group of size at least
two, take a disjoint odd cycle with at
least that many edges, and distribute the
cycle edges among the modes of that group,
using every mode at least once. Each edge
stands for a two-word synchronous issue
requirement. Selecting all modes of the
group includes the entire cycle. Omitting
any one removes at least one edge and
leaves paths. Disjoint gadgets then realize
exactly the chosen forbidden groups.
In particular, checking every pair can pass
while three modes are incompatible; longer
odd cycles can make every proper subset
pass. If every pair of modes is incompatible,
each mode needs a distinct early layout
message despite individual feasibility on
two banks. This construction establishes
a limit on tests using only the number
of routes, common storage size, or pairwise
comparisons. It does not assert such
worst-case families occur in convolution.

The [Wan phase-notice test](https://github.com/Vokerlee/tensor-inference-experiments/blob/eb77278fae00fdfa974400d8939d2a65499e4627/reports/statistics/2026-12-20-wan-intake-information/README.md)
provides the relevant negative control.
The notification names the phase of
competing service, not a new layout or
arithmetic route. At the shared verified
capacity a fixed schedule reaches the
common worst deadline for each lowering.
A notice at the competing job's start
helps retain separate per-world targets,
without changing stored address layout.
Those data do not establish incompatible
bank assignments or a gain from disclosing
a route before materialization. A shared
layout candidate has to be rejected by
a read-set or service incompatibility
before the added mode metadata gets any
credit.

## The same command list can hide incompatible address histories

The
[SANA undisclosed-reader replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/33d0f88b143f7dfaa0c54163775b1863a6f316e3/reports/statistics/2026-12-20-sana-late-reader-prefix/README.md)
permits two bank-local assignment histories at
5,632 B. In the archived result, the grouped
plans for request 0 and requests 8 or 17 have
the same entire symbolic command prefix
through tick 23, same bank allocation sizes
and same aggregate boundary state. These
commands carry panel IDs instead of resolved
SRAM addresses. Consequently their equality
does not establish an observation-blind
pre-disclosure prefix.

The [replay code](https://github.com/Vokerlee/tensor-inference-experiments/blob/33d0f88b143f7dfaa0c54163775b1863a6f316e3/scripts/check_sana_late_reader_prefix.py)
assigns original panels by stream index parity
and gives each new result the first free slot
on its designated bank. At the grouping tick
it releases already-read originals that are no
longer possible late obligations. This binding
rule determines the following address cut
directly from the published command list.
Use zero-based slots within bank zero.
Before tick nine its four prior results
\(0,2,4,6\) occupy slots \(9,1,2,3\);
the six retained originals \(0,8,10,12,14,16\)
occupy slots \(0,4,5,6,7,8\). All ten slots
are therefore occupied.

| Tick-nine knowledge | Required originals among 0 and 8 | Slot for new result 8 |
|---|---|---|
| No grouping signal | Both remain possible | None on bank zero in this prefix |
| Group \(\{0\}\) | Keep original 0 | 4, released by original 8 |
| Group \(\{8,17\}\) | Keep original 8 | 0, released by original 0 |

Original 17 is in bank one and has not been
read there at this point. The tick-nine
command list contains the same write of
result 8 and the same read of panel 9
in both branches. The physical difference
is the address and the original that stays
live. No still-live original needs to be
moved in this witness. Treating the write
simply as “one output word” would erase
the dependency on the signal. Conversely,
charging a remap of a live original would
overprice the demonstrated mechanism.

Within the archived schedule menu, the
two groups are sufficient for the matched
34-tick bound and a common group fails.
Thus at least two distinguishable messages
are needed for this fixture and one bit
suffices at the tested tick-nine delivery.
The published search verifies tick ten
already fails for the pinned grouping,
not for every possible new interface or
higher-bandwidth hint. The eventual exact
request remains undisclosed until tick 23.
This checks a concrete use of early
information while leaving the source of
that signal open. Since the late request
is a controlled external choice on the
same captured activations, a function of
those activations alone cannot distinguish
the two branches in this replay. A real
reader descriptor would have to come
from graph control or another source
that changes with the reader choice.

## When faster individual completion changes a streaming period

Use a fixed physical schedule template for a repeated
tile, including resource order, issue, writes and
returns, buffer reuse and credits. An event edge
\(e=(u,v)\) with delay \(d_e\) and nonnegative
integer displacement \(q_e\) requires
\(t_v(k+q_e)\ge t_u(k)+d_e\). The displacement counts
which future tile the dependency constrains.
Assume no positive-delay cycle with total
displacement zero. For a periodic schedule
\(t_v(k)=k T+\phi_v\), the exact minimum feasible
period is
\[
  T_* = \max_{\gamma:\,q(\gamma)>0}
       \frac{d(\gamma)}{q(\gamma)},\qquad
  d(\gamma)=\sum_{e\in\gamma}d_e,\quad
  q(\gamma)=\sum_{e\in\gamma}q_e .
\]
This is the classical cycle-ratio condition for
[max-plus event graphs](../../literature/papers/1992-baccelli-synchronization-linearity.md).
Summing the inequalities around a cycle gives
necessity. For sufficiency, the phase constraints
become ordinary difference constraints with edge
weights \(d_e-q_eT\), and have a solution exactly
when no cycle has positive weight. Integer phases
and period are possible at the ceiling of the
ratio when edge delays are integer. Only simple
cycles need to be considered, provided the
zero-displacement cycles satisfy feasibility.

In a fixed template, replacing delays by
\(d_e+\Delta_e\) preserves a target \(T\) exactly
when every cycle satisfies
\[
  \sum_{e\in\gamma}\Delta_e
     \le T q(\gamma)-d(\gamma).
\]
This compares shortening and overhead on the
*same* paths. At the old optimum every critical
cycle must shorten for a strict improvement, and
any other cycle must stay below the old threshold.
A shorter one-tile output path need not change
any such cycle. Parallel copies or wider queues
can change the displacements or dependency
edges. They require a new feasible template,
particularly when buffer address overlaps
or shared readers prohibit the proposed reuse.

A shared reservation policy across several
phases adds a second constraint. If each
phase \(s\) changes only the delays and one
common offset vector must serve them all,
that vector must satisfy the componentwise
maximum delays \(\widehat d_e=\max_s d_{e,s}\).
Therefore its period is the cycle ratio of
\(\widehat d\), which can exceed the maximum
of the individually scheduled phase periods.
For example, take the two edges
\(A\to B\) in the same tile and
\(B\to A\) in the next tile, with delay
pairs \((5,1)\) and \((1,5)\).
Each phase admits period six, while a common
reservation of the same phases needs period
ten. This conclusion concerns fixed offsets
shared across phases. An early scheduling
decision, ready-driven issue or buffering can
change the result, but must be compared with
all such interfaces already present. The
example is not a bound for unrestricted
dynamic dispatch.

The [local inverse link witness](ARCHITECTURE.md#when-a-local-inverse-changes-the-device-service-budget)
shows the relevant bottleneck in a compiled
Winograd template. Sixteen matrix issues per
tile at one issue per tick and 6,144 B per
tile on a 384 B/tick half-duplex link both
impose a period of sixteen. The stated
prefetch, inverse and egress buffers attain
that period. Saving matrix issue with link
traffic unchanged, or reducing link traffic
with issue count unchanged, cannot shorten
this period. FP32 external return instead
needs at least 32 ticks on the link
under the same prepared LHS supply.
At the saturated local 16-tick target, an
observer serialized on one of the two
resources must displace enough service
there or lower its exposed cost to zero.
Avoiding costs on a private noncritical
path does not change these lower bounds.
The [same-depth Wan study](COMPOSITION.md#repeated-early-descriptors-at-one-wan-site)
does not record a periodic pipeline, so its
individual oracle margins cannot be substituted
for changes in these cycle weights.

## When processing K packets early shortens the late path

Consider a gate or publication barrier at time zero. Fix a baseline
that consumes \(P\) unit matrix issue slots after that barrier for
one output obligation. Leave any work already overlapped by the
baseline in place. A candidate lowering uses \(E\) eligible early
packets and \(L\) gate-dependent late packets, counted over all
affected output panels. All early packets have their operands and
weights ready in time for any of \(a\) reserved pre-barrier issue
slots. Unissued early packets can still run after the barrier.
After it, matrix issues have one slot per tick in this model and
all other added critical-path work is represented by a fixed
nonnegative suffix \(h\) in the same units. This includes any
unhidden merge, scaling or movement compared with the baseline.
The barrier time, the baseline suffix, numerical tolerance and
common resource reservations are matched. If an added activity
also consumes a pre-barrier slot, remove that slot from \(a\).

Let \(\Delta=E+L-P\) be the total change in packet issues.
The exact gain in this restricted calendar is
\[
         P-\bigl(L+\max(0,E-a)+h\bigr)
           =\min(a,E)-\Delta-h .
\]
At most \(\min(a,E)\) issues can leave the late path. Filling
those free slots and issuing the remaining packets subsequently
attains the count when the stated readiness and suffix assumptions
hold. If early issue times are constrained by different release
and overwrite windows, replace \(\min(a,E)\) by the maximum
schedulable early issue count for those windows. The formula is
then exact only if its maximizing early schedule leaves the assumed
same suffix and the late packets can indeed use consecutive slots.
A more constrained schedule can use the simplified gain as an
upper bound if its overhead is known to be at least \(h\).
This test treats the operation-level gate as one cut. A baseline
whose packets see gates at different times can exploit those earlier
events and must be compared on its own actual calendar.

### Native packets and repacking

For a fixed partition into native K packets, let \(F\) packets
be wholly early and \(M\) be split between early and late columns.
Suppose no issue can combine nonempty columns from different
native packets. Each split packet has two issued versions with
masking or padding, so \(E=F+M\) and \(\Delta=M\). The
gain simplifies to \(\min(F,a-M)-h\). With no wholly early
packet, the native split cannot accelerate this matrix issue path.
A mixed packet may still have separate value for freeing a reader
or reducing late argument bytes. Those benefits require their own
service and lifetime accounting. In the equal-cost ideal model,
if all early columns have certified nonnegative error charges and
no obligation requires processing a mixed packet early, moving that
packet entirely to the original late route weakly improves both
the time bound and the error certificate.

Now grant arbitrary repacking of \(n\) columns into packets of
width \(k\) within one output panel. If \(e\) columns run
on the early path, the counts are \(E=\lceil e/k\rceil\),
\(L=\lceil(n-e)/k\rceil\), and the packed baseline has
\(P=\lceil n/k\rceil\). The overhead \(\Delta\) is either zero
or one because of the ceiling sum. The same bound applies per
separately packable group. Group requirements, panel boundaries or
kept bank assignments can make those spare slots nonexchangeable.
A new ordering also needs matched weights, scale metadata, and the
operand exchange paths; the arithmetic packing count grants that
service and does not justify a hardware peak-issue claim.

The cheaper sufficient error certificate uses a nonnegative charge
per early column from the
[receiver-level bound](COMPOSITION.md#the-smallest-worst-case-error-of-an-early-gate-record).
When native packets all have equal storage and issue cost, no
individual window constraints and no need to process partial packets,
the least certified error charge for any \(q\) wholly early packets
is the sum of the \(q\) smallest packet charges. Select the
largest \(q\le a\) whose sum is within the available tolerance,
then compare its saved issues against the suffix and its feasibility
against capacity. This is optimal for the scalar sufficient
certificate in that packet model. With static compatibility groups
or per-row tolerances, discarding one packet changes different
budgets and the one-dimensional sorting rule need not survive.
Runtime column sorting is not a free replacement for sorting
whole-packet charges.

## Which early issues can share a result arena

The [single-barrier gain](#when-processing-k-packets-early-shortens-the-late-path)
counts how many issues leave the late path. A shared accumulator
arena can bound that count even when the issue slots themselves
are feasible. Let tile \(i\) need \(p_i\) unit early issues at
distinct ticks from a known set \(S_i\). The issue port has one
available slot at each named tick. The first early issue reserves
\(b_i\) bytes through the last reader, with fixed release boundary
\(d_i\) after all its early issue slots. No recomputation, spill
or change to the result representation is allowed in this version.
At integer cut \(t\), after releases and before the issue of
tick \(t\), the arena's remaining budget is \(C_t\).
An early state is active if it has issued before \(t\) and
\(t<d_i\).

For any subset \(J\) of tiles with \(d_i>t\), at most
\[
       n_t(J)=\left|\bigcup_{i\in J}
                    \{s\in S_i:s\ge t\}\right|
\]
issue slots remain in their joint future. If \(A_t\) is the
set of live tiles, necessarily
\[
   \sum_{i\in J\cap A_t}p_i\ge
       \max\left(0,\ \,\sum_{i\in J}p_i-n_t(J)\right).
\]
Indeed, every unopened tile in \(J\) must put its entire
demand in the future union, even if it is granted all those slots.
Combine this inequality with \(\sum_{i\in A_t}b_i\le C_t\).
For equal requirements \(p\) and sizes \(b\), the shortage
divided by \(p\), rounded upward, is a minimum number of live
records costing \(b\) bytes each. For variable sizes, the
cheapest subset of \(J\) carrying enough total \(p_i\) gives
a necessary memory price at that cut. Allowing all slots in the
union to serve the unopened tiles makes this a lower bound.

There is also an exact minimum-live-bytes test for **one cut**
when other cuts' storage limits are relaxed. Propose a set
\(A\) of tiles that are allowed to be active there, and remove
from all other not-yet-retired tiles every eligible slot before
the cut. Match \(p_i\) units from each tile to its remaining
slots, with each slot serving at most one unit. Assigning units
from a tile to ticks is ordinary integer bipartite flow. A
saturating flow implies that only tiles in \(A\) can be active
at the cut. Conversely, every schedule supplies such a matching
for its actual active set. Minimize \(\sum_{i\in A}b_i\)
among feasible choices. This step may need a subset search.

### Independent minimum at each cut need not be attainable

Use four equal-size tiles, one issue per tick and two result
slots. Tile \(A\) issues at tick 0 and retires at boundary 4.
Tile \(B\) needs one issue at tick 1 or 4 and retires at 7.
Tile \(C\) needs one issue at tick 5 or 7 and retires at 8.
Tile \(D\) needs two issues from \(\{2,4,7\}\) and retires
at 8. The sets may reflect operand and bank exclusions.

At cut 6, \(B\) is active and \(D\) must have started,
because it has only one eligible tick left. Thus \(C\) must
wait until tick 7. That forces \(D\) to ticks 2 and 4 and
\(B\) to tick 1, so at cut 3 the three states \(A,B,D\)
are all live. The assignment \(A0,D2,D7,B4,C5\) satisfies
cut 3 but fails cut 6. The assignment \(A0,B1,D2,D4,C7\)
satisfies every cut except cut 3. Because the first assignment
satisfies cut 3, all cuts pass individually, yet no common
assignment satisfies them together.

For interchangeable storage slots, an exact joint feasibility
test can propose reservation starts for all tiles, match their
allowed suffix issue sets and check the resulting simultaneous
lifetimes, as in the
[fixed-end storage construction](#exactly-pricing-word-pool-and-whole-packet-assembly).
Account separately for actual bank and address placement.

## Choosing context boundaries with ordered deadlines

Use the [allowed-offset intervals](FORMAT.md#redistributing-a-dyadic-scale-across-fixed-mx-payloads)
or any finite set of valid weight contexts for each row or tile.
Let \(I_i\) be the contexts that can serve ordered job \(i\),
with release \(r_i\), service time \(p_i\) and completion
deadline \(d_i\). One context is active. Programming a different
context occupies the service resource for \(\sigma\) time units
after the last job using the previous context. Programming may
begin before operands of the next job are ready. There is no
overlap with any job using that resource and no second context
programmed in parallel. The initial warm context is known.
First consider a fully revealed trace.

Ignoring setup timing, the minimum number of runs is attained
by taking the longest feasible prefix with a common context and
repeating. Every solution's first run ends no later than that
prefix. Extending it to the prefix can drop whole runs or
shorten the first surviving run, since any subset of a feasible
run remains feasible. Induction gives the minimum run count.
If an initial warm-context prefix is used, taking its longest
compatible prefix is optimal among schedules with that choice
by the same argument. Compare its subsequent paid runs with
the case that pays for an initial programming event. For
intervals, maintain their intersection while extending each run.
This differs from counting prepared contexts without a fixed order.

The longest-run rule does not minimize completion time with
nontrivial release dates. For that objective, let \(F_j\)
be the earliest completion of the first \(j\) jobs while
meeting their deadlines, and \(F_0=0\). For each candidate last
run \(i,\ldots,j\) with a nonempty context intersection and
finite \(F_{i-1}\), compute
\[
  t_{i-1}=F_{i-1}+\sigma,\qquad
  t_k=\max(t_{k-1},r_k)+p_k\quad(i\le k\le j).
\]
For \(i=1\), omit the setup if the warm context belongs to
the run intersection. Reject a transition if any \(t_k>d_k\).
Take \(F_j\) as the minimum finite \(t_j\).
The recurrence permits a paid programming time even if a
chosen context happens to coincide with the previous run's.
Such a schedule is implementable by retaining that context and
idling for that time, or by merging and omitting the delay.
Conversely an optimal schedule decomposes into actual context
runs, whose transitions have the stated setup duration and
whose earliest completion times are obtained by the recurrence.
Replacing a prefix with an earlier completion cannot delay
a permitted new setup. This proves optimality with the given
release, deadline and setup rules, without storing the final
context of each prefix. Scanning run endings for each start
incrementally takes quadratic work for scalar intervals.
For unequal context-to-context setup costs or prefetched
contexts, the final context or a richer resource state must
remain in the optimization.

For a concrete example take initially active context 0 with
\(I_1=\{0\}\), \(I_2=\{0,1\}\), \(I_3=\{1\}\).
Let \(p_i=1\), \(\sigma=5\), and releases be
\((0,10,11)\). Keeping the first two jobs in context 0 gives
completion ticks \((1,11,17)\). Programming context 1 after
the first job fills the idle interval instead and gives
\((1,11,12)\). Both use one switch. A final deadline of 12
is feasible in the second schedule. If the releases are
\((0,1,2)\), the same jobs cannot finish before tick 8:
three issues and a required five-tick switch occupy one
resource. The same context requirement gives fully hidden or
fully exposed setup in the two release regimes.

### A revealed context choice can remove the idle hiding window

Suppose the single-context engine must choose between two
disjoint context sets at an observation boundary \(r\).
Either demand is possible and both have identical observations
before \(r\). Assume a serial destructive programming job
with no separately ready destination, so at most one choice
can be ready or in progress at the boundary. Before revelation,
a programming decision cannot depend on the unrevealed demand.
For one allowed continuation the required context then needs a
full new programming interval. In the worst case the next
job cannot complete before \(r+\sigma+p\), even if the
entire interval before \(r\) had enough spare issue time.
Waiting and programming the revealed alternative attains
that bound under the stated model. A second issue-ready context,
an earlier fact that identifies the continuation or an
in-context correction can change it. Off-array copies of the
contexts alone cannot change it.

The fully revealed schedule is an optimistic compiler control
for runtime-dependent contexts. A claimed hardware win may
compare against that optimistic control and pay the actual
correction availability, receiver deadlines and buffer state.
When the clairvoyant control already meets the same times,
a claimed dynamic advantage instead needs evidence about what
information the deployed scheduler can observe before setup.

## Preparing late-choice contexts to different depths

The [serial late-choice limit](#choosing-context-boundaries-with-ordered-deadlines)
assumes one active context and no persistent preparation of
alternatives. A different interface can stage independently
restartable prefixes of several context loads. The load
prefixes occupy real storage and have to survive until the late
choice. The amount of preparation needed then depends on the
receiver deadline, not just on the number of incompatible choices.

Fix an early observation and its possible late histories \(h\).
Their exact admissible context sets \(I_h\) are intervals over
a finite ordered scalar menu, such as the
[compatible MX offsets](FORMAT.md#redistributing-a-dyadic-scale-across-fixed-mx-payloads).
All new contexts take \(\sigma\) service units to prepare from
scratch on a serial resource. Before a common reveal boundary
\(r\), reserve \(T\) units of free preparation service and
at most \(B\) equally sized independently addressable staging
slots. A context started early reserves one slot even when
only part of it is present. Initially ready contexts can be
handled by removing the histories they already serve, then
charging their reserved space. After revelation, the chosen
context alone can finish on the serial resource. Let
\(s_h\) be the free post-reveal preparation service before
the actual issue deadline for history \(h\), after reserving
reader service and other work. No extra output delay is
allowed. Use integer service units, disallow histories
without a valid context or nonnegative remaining execution
time, and assume every candidate early prefix is available
for the whole early window.

Preparing \(x_c\in[0,\sigma]\) units of context \(c\)
before revelation is enough on history \(h\) exactly when
some \(c\in I_h\) has
\[
                  x_c\ge w_h=\max(0,\sigma-s_h).
\]
A zero threshold needs no staged slot. All other thresholds
have to be met by the **same early choice of staged prefixes**.
Hence feasibility in this interface is equivalent to finding
prefix lengths with
\[
      \sum_c x_c\le T,\qquad
      |\{c:x_c>0\}|\le B
\]
that cover the positive-threshold demands. Necessity follows
by counting service before and after the late choice.
Sufficiency follows by preparing the selected prefixes in any
order in the free early slots and completing the selected
context after reveal. If context-specific releases, bank
placements, a destructive setup job or a programming order
forbids such an independent prefix, this equivalence does
not apply without modelling that additional state.

### Exact interval recurrence

In a contiguous sub-menu \(J\), pick an interval \(I^*\)
contained in \(J\) with the largest remaining threshold \(w^*\).
A feasible preparation must include some point \(c\in I^*\)
at depth at least \(w^*\). It suffices to give it exactly
\(w^*\) in this subproblem, because no interval has a higher
threshold. Every interval containing \(c\) is now covered,
and each remaining interval lies entirely to its left or right.
Let \(F(J,b)\) be the minimum early service allowed by at most
\(b\) staged slots on that sub-menu. The exact recurrence is
\[
 F(J,b)=\min_{c\in I^*,\,b_L+b_R\le b-1}
  \left(w^*+F(J_{<c},b_L)+F(J_{>c},b_R)\right).
\]
A sub-menu with no positive demand costs zero, and nonempty
demand with no slots is infeasible. At each recursive split
only intervals contained in the remaining sub-menu are relevant.
The pivot argument proves both directions and yields a finite
table over sub-menus and capacities. Unequal slot costs can
replace the unit slot subtraction if contexts still occupy
independent slots and have the same setup-time model. With
indivisible full loads and the same common cut, the older
ordinary interval cover is the special case where every
positive demand requires a full prepared context.

Optimizing each deadline class separately can underestimate
the cost. On offsets 1, 2 and 3, require depth five for
intervals \([1,2]\) and \([2,3]\), and depth two for
\([1,1]\) and \([3,3]\). At depth five one point suffices,
but it must be 2. At depth two the minimum is two points,
and they must be 1 and 3. These minima cannot be nested.
With two staging slots the only possible support is \(\{1,3\}\),
both at depth five, costing ten early service units.
With three slots, preparing \((2,5,2)\) costs nine, which is
optimal: either offset 2 is prepared at depth five and the two
singleton demands still cost four, or offsets 1 and 3 both
need depth five. With just nine early service units, the third
staging slot therefore changes feasibility even though no
individual class needs three contexts.

An earlier observation partitions the late histories before
staging. Under mutually exclusive executions the same arena
and setup resource may be reused across those cells, so size
the resources for the largest conditional requirement at the
chosen budget. An observation after staging cannot supply that
partition retroactively. A local correction that provably
serves some histories within their deadlines can remove just
those interval demands, but its parameters, arithmetic and
needed retained inputs still consume the declared resources.

## The remaining reader response determines live correction state

Fix a legal ordered calendar of origin arrivals and exact
reader publications. Take a cut after each event that
can separate arrivals from publications. Condition on
fixed metadata and residual values available wherever
needed. Past arrivals cannot be reread, past publications
cannot feed back, and the set of possible remaining inputs
is the same for every admitted past at this cut. Further
assume that every reader is ready by its publication event,
meaning its required exact output is determined by the
arrivals up to that event. A publication includes every
history-dependent value the receiver requires at that
boundary. All other history-dependent data surviving the
cut count toward the state.

For each possible past, consider its function from the
remaining arrivals to the tuple of still-unpublished
reader outputs, indexed by publication event. The number
of distinct such functions is exactly the minimum
number of distinct logical states at the cut. For the
lower bound, different functions disagree on a common
continuation. Equal states followed by that continuation
would give equal outputs, violating the contract.
For sufficiency, store a label for the function. At an
arrival, restrict the function to the newly received
value. At a publication, its next output is independent
of future arrivals by the readiness condition, so emit
it and delete that tuple component. Each operation
determines the next label from the present label and
event. Independently minimal label widths at all cuts
are thus simultaneously achievable by unrestricted
event transitions. This is a fixed-width state result.
If transition scratch, combinational depth, ports
or runtime metadata constrain the implementation, those
costs must be proved separately. The same-continuation
assumption matters: conditioning on past-dependent
sets of legal continuations makes equality of functions
on a shared domain unavailable as a general partition.

For independent finite origins in the
[mixed reader construction](COMPOSITION.md#shared-translation-state-at-a-mixed-reader-cut),
write \(P_t\) for the arrived origin indices and \(F_t\)
for the pending reader rows. Let \(A_{P_t}\) be the
joint alphabet for the arrived origins, with a product
set across the cut, and \(B\) the fixed matrix of
correction coefficients. Two pasts induce the same
remaining response if and only if their partial
corrections \(B_{F_t,P_t}a_{P_t}\) agree. Their future
contributions are equal for each common continuation,
and an unequal partial correction then remains unequal
in the exact output. The bit bound and a realizing
logical state are therefore
\[
             \left\lceil
               \log_2 |B_{F_t,P_t}A_{P_t}|
             \right\rceil .
\]
An arrival adds a column times its origin to the
pending response. A publication reads the completed
correction row and removes it. At a final cast the
partial-sum image is still sufficient when it supports
the specified final operation, but may be too fine:
different partial sums can give identical rounded outputs
for every allowed continuation.

For a service comparison take independent unsigned
eight-bit origins \(a,b\), with \(a\) arriving first.
The exact required reader corrections are \(a\) and
\(a+b\). If the linear reader of \(a\) can be served
before \(b\) arrives, the needed state between events
is eight bits through that publication and nine bits
after arrival of \(b\). Storing \(a\) until the
arrival and then keeping their nine-bit sum realizes
the bound with one addition. If both publications
must follow \(b\)'s arrival, then at the cut before
either publication the reachable pairs \((a,a+b)\)
are all distinct, so the exact minimum is sixteen bits.
The same alphabet, coefficients, eventual outputs
and latest deadlines can exhibit either peak, with only
the early service opportunity changed.

## When late recoding lowers peak reserved storage

Fix a calendar, capacity arena and exact reader contract.
Let \(A(t)\) count all other live reservations. Let
\(R(t)\) count the reserved raw representation under
the baseline, including any alignment or inability to
release a suballocation. Its peak is
\(P_R=\max_t[A(t)+R(t)]\). In the recoded schedule,
let \(R'(t)\) count still-reserved raw bytes, \(C(t)\)
the narrow allocation, and \(E(t)\) additional
metadata, alignment and conversion scratch charged to
the same arena. Bytes in an overlapping allocation
count only once, provided an address-level witness
establishes safe reuse. If the remaining reservations
and their calendar are unchanged, the corresponding
peak is exactly
\[
  P_C=\max_t\big[A(t)+R'(t)+C(t)+E(t)\big].
\]
The representation wins at capacity \(Q\) exactly
when every cut of its legal schedule stays within
\(Q\) while some cut of the baseline exceeds \(Q\).
In particular, if an unavoidable predecision cut
already attains \(P_R\) in the same arena, late
recoding cannot strictly reduce that peak. If either
plan changes the rest of the graph schedule or permits a
different buffer placement, recompute its own profile.
This criterion cannot exclude such alternative
placements by reasoning about the fixed calendar alone.

For a constructive reuse route, suppose the original
source is an aligned contiguous allocation of \(n\)
blocks of stride \(r\), and each compact output has
an aligned stride \(s\le r\). Assume all raw-value
readers of a block have finished or can use its
new exact encoding. Read blocks in increasing order
into sufficient conversion scratch, then write each
compact block to its location in the front of the
same allocation, after the read completes. For
zero-based block \(i\) the compact store ends by
\((i+1)s\le(i+1)r\), the start of the first unread
block. It therefore neither corrupts an unread
block nor overlaps any preceding compact block.
Once complete, the suffix beyond \(ns\) is
reusable if the allocator can shrink or release that
range. Intermediate holes are reusable only with
addressable suballocations. Without that property
the complete raw reservation remains charged until
shrink. A format header must live separately or
preserve the same last-read inequality after shifting
addresses. This witness controls overlapping storage,
not bank conflicts or elapsed conversion time.

As an illustrative calendar, consider one initial
1 MiB raw tile with no other coincident reservation,
followed later by a reader that needs the source and
has a 768 KiB live workspace. Suppose a half-sized
exact representation is admitted and an in-place
conversion can run between them with at most 64 KiB of
scratch and metadata, of which at most 32 KiB remain
when the later reader starts. The raw route peaks at
1,792 KiB. The recoded route peaks at most at
1,312 KiB. A separate full compact allocation cannot
meet a 1,408 KiB capacity if it must coexist with
the whole raw tile before release, even without
scratch. If the 768 KiB workspace instead coincides
with the unavoidable raw prefix, the fixed-calendar
improvement vanishes. The positive case assumes no
legal earlier consumption or backing reread that
satisfies the same service calendar. It does not
rule them out for an actual model.

## When a K-prefix loses to completing whole rows

Fix a two-phase shortcut schedule with identical
independent output rows, \(k\) ordered K panels per
row, and one common final retirement deadline. Let
\(R\) be the retained raw bytes for a whole row if
projection is late, \(F\) the bytes of its completed
early result, and \(P_p\) the bytes of the exact
resumable accumulator state after a prefix of \(p\)
panels. For this comparison assume all panels are
available early, panel work is additive with the same
charge in both phases, there are no row-specific
deadlines, and raw suffix bytes are proportional to
their panel count. The required suffix is retained
through the phase boundary. Any format headers, fixed
packet costs or rounding state have to be included
in the appropriate quantities to apply this model.

Let \(\lambda=p/k\) for \(0<p<k\). Prefixing every
row shifts the same panel work into the early phase as
completing a fraction \(\lambda\) of the rows there,
when the latter row count is integral. They retain
respectively
\[
        (1-\lambda)R+P_p,\qquad
        (1-\lambda)R+\lambda F
\]
bytes per row on average across the boundary.
Therefore \(P_p\ge\lambda F\) excludes a storage
advantage for prefixing in this comparison. With
\(P_p>\lambda F\) the whole-row split strictly
improves it. The comparison also applies to a
charged set of partly processed rows if that set
has an integral total of full-row work and the same
additive assumptions hold. Physical packets,
additional state ports, different panel programming
costs, or an external raw reread need a matched
resource comparison. This result does not equate any
two device schedules by their matrix issue counts.

The same-accuracy control completes each chosen
row using the declared accumulation order and
terminal cast. A resumed prefix must preserve the
actual state of that same accumulation and all
rounding obligations. Separately reducing the suffix
and combining two FP32 results can change the
reference. If a rounded pending-output record or
smaller exact accumulator representation is
available, its certified width may reduce \(P_p\);
one cannot simply use \(F\) when the suffix still
affects final rounding.

Availability can reverse the decision. For example,
take two rows and two ordered K panels per row,
with the first panels available before a fence and
both second panels arriving after it. Give the
shortcut two legal early and two legal late matrix
issue slots before the common deadline. Each early
issue can save its accumulator state and each late
issue can restore the appropriate state, with
separately reserved transfer slots before reuse.
The prefix route uses two early and two late issues,
preserving the arithmetic order of both rows. A
whole-row early/late split cannot complete either
row early and needs four late issues. The result
depends on actual arrival or service restrictions
and is not an argument for splitting a schedule
that already provides complete early rows. The
extra retained state is mandatory for this witness
unless another legal way of reconstructing the
prefix is available.

## Early work must cover the remaining critical paths

Fix a placed post-fence event DAG, including resource
order and every dependency on saved state. Assume
its time origin is the common producer root and all
releases within it are expressed relative to that
root. Let \(L\) be the baseline longest path to the
required final event, and \(\ell(P)\) the baseline
length of one such path. A candidate moves some
service before the root, removing \(M(P)\) ticks
from its edges, and adds \(A(P)\) ticks of restore,
conversion or other service along those edges. This
description applies only if the resulting edge delays
are nonnegative and accurately describe the new
placed tail, with any new operation represented on
a common graph by a zero-duration baseline edge.
Let \(\delta\) be the measured or proved change in
root time, positive for a delay. The exact final
time saving on this fixed graph is
\[
  \min_P\big[L-\ell(P)+M(P)-A(P)\big]-\delta .
\]
This follows by subtracting the new longest-path
length from the old and then charging the root
shift. Thus a target saving \(q\) requires
\(L-\ell(P)+M(P)-A(P)\ge \delta+q\) on
every path. Multiple protected endpoints can each
have their own slack and shift requirements.
Calculate this by graph passes, not by explicitly
enumerating all paths. If moving work changes the
resource order or other releases, reconstruct the
tail graph rather than reusing its path identities.
Independent absolute-time releases can be included
from a common absolute origin instead of treating
all of them as shifted by the fence.

This target test explains two selection effects.
Two equal parallel tails can each require one
moved task: moving only one does not improve the
finish, while moving both does. An individually
profitable-action filter loses that gain. Conversely
two unit moves on one tail of length \(L\) with
an alternative of length \(L-1\) each improve
the finish by one when chosen alone. Combining
them still improves by one. Summing individual
benefits loses the alternative critical path.
Both hold even with zero root shift and zero
restore cost.

## One tick of earlier finish as a critical subgraph cut

For a fixed integer-tick tail, consider a restricted
planning problem with no root delay or new
post-fence work. Each eligible action independently
removes at least one tick from one particular
edge. Every chosen action can legally be moved
into reserved early service, with its numeric
contract and state lifetime verified. All carried
records coexist at the common root, and their
byte costs add. The least carry cost for improving
the final time by at least one tick is the
minimum source-to-final edge cut of the baseline
critical subgraph, with edge capacity equal to the
byte cost of moving its action and ineligible edges
uncuttable.

To establish this, let \(d(v)\) be maximum time
from the root to event \(v\), and \(r(v)\) the
maximum remaining time to the final event. Retain
edges \(u\to v\) of baseline delay \(w\) satisfying
\(d(u)+w+r(v)=L\). Every such edge lies on
a baseline longest path, and along such an edge
\(d(v)=d(u)+w\). Therefore every root-to-final
path through only retained edges is critical. The
deadline improves by one tick exactly when the
chosen edges intersect every such path: unmodified
noncritical paths already have at least one tick
of slack, and delay reductions cannot lengthen
them. The minimum additive cut is consequently a
lower bound and is attained by choosing its edge
actions under the stated independent feasibility.
Uncuttable paths exclude the one-tick target.
In an implementation, an ineligible edge may be
represented by a capacity exceeding the sum of
all possible move costs.

This result does not apply when moves contend for
the same early slot, a shared record pays for
several edges once, or a restore creates a new
ordering dependency. Those cases keep the general
path and capacity constraints. A larger target can
also require paths that were near-critical in the
baseline.

## A critical cut must fit one common early calendar

Extend the [one-tick carry problem](#one-tick-of-earlier-finish-as-a-critical-subgraph-cut).
Each eligible edge action now requires one unit of
service on a common port before a protected root.
Fix its permissible interval \(I_e\) of early slots
and the available integer capacity \(k_t\) in each
slot after all mandatory producer reservations.
Assume these windows include the actual operand
ready times and state write deadlines and that
selected actions have no other early dependencies.
All carried records remain live at the root and their
byte costs add. Retain the same tail graph and
one-tick target, with no additional restore cost
or shift of the root.

A candidate meets the target exactly when there is
one directed critical cut \(C\) such that its total
carry fits memory and
\[
           |\{e\in C:I_e\subseteq I\}|
                \ \le\ \sum_{t\in I} k_t
            \qquad\text{for every slot interval }I .
\]
Necessity follows because those jobs can only use
that interval. For sufficiency, any collection of
its jobs has a union of eligibility intervals.
Each component of that union contains the entire
window of each job it intersects. The displayed
test bounds the number of such jobs by that
component's capacity. Summing over the disjoint
components gives the capacitated Hall condition
for every job collection. Hence a matching into
the early slots realizes the cut. Arbitrary
eligibility sets can use the general matching rule
without the interval simplification. It suffices to
consider outgoing cut boundaries of source-side sets:
given any separating action set, the vertices still
reachable after removing it give such a boundary
contained in the action set. With nonnegative bytes
and service only consumed by chosen actions, dropping
the extra actions cannot hurt.

This yields a compact joint formulation. Assign
binary source-side labels \(y_v\) with root label
one and final label zero. Give each eligible edge
a binary action flag \(x_e\) and require
\(x_e\ge y_u-y_v\) for each edge \(e=(u,v)\).
An ineligible edge instead imposes \(y_u\le y_v\).
Combine the memory bound and the displayed
interval inequalities on \(x_e\), or use slot
assignment variables. The formulation does not
require enumerating critical paths. It enforces
one placement choice across all interval tests.

Two cases preserve simpler exact algorithms.
When all actions have the same carry cost and the
same early window, the minimum-cardinality
critical cut suffices if its size fits both the
window capacity and the byte budget. Also suppose
the critical subgraph consists of internally
disjoint root-to-final paths. At optimum use one
eligible action on each such path. Build a
bipartite assignment between the paths and the
early slots, with each path-slot edge priced as
the cheapest action on that path capable of
using that slot. A complete minimum-cost matching
then gives both the least carry and its timing
witness, even with different windows and costs.
Paths that share actions do not satisfy this
reduction.

### Separate interval cuts can give a false pass

Take two successive pairs of parallel critical
edges. The first pair joins the root to a middle
event, and the second joins that event to the
terminal. Every edge costs one byte and can
remove one tick. Both edges in the first pair
can use only early slot 1 and both in the second
can use only slot 2. Each slot has capacity one.
Every critical cut contains a whole pair. Its two
jobs need the same unit-capacity slot, so the
target cannot be met at any byte budget.

Nevertheless the minimum carry cut uses two
bytes and the aggregate early capacity is two.
For each singleton slot separately, there is a
cut needing zero jobs in that slot, namely the
other pair. The minimum over cuts of the forced
demand in the full interval is two, which also
fits. Thus even a separate minimum cut for every
interval fails to certify one jointly feasible cut.
A linear relaxation of the joint formulation can
likewise set \(y_{\rm middle}=1/2\) and every
\(x_e=1/2\), fitting both slots with two total
bytes. Equivalently, the equally weighted average
of the two cuts satisfies all linear service
budgets. This proves that a nonnegative weighted
sum of those budgets paired with an unconstrained
minimum cut cannot exclude the example. The
integral selection or an appropriate additional
structural constraint is essential.

## When a bank assignment determines the return slot

Extend the [critical cut and calendar test](#a-critical-cut-must-fit-one-common-early-calendar)
to an early unit action that uses one bank-read
slot \(r\) and one return slot \(v\). Reserve all
mandatory work before counting the free capacities
of these slots. Assume that whenever an action uses
\(r\), its return is forced to use the same
\(v=\phi(r)\), independent of which action was
chosen. For example, \(r\) can be a bank and issue
tick and \(\phi(r)\) its fixed routed return
endpoint and latency. Each action's eligibility set
contains only reads whose forced returns meet that
action's own deadline and destination constraints.
The pipeline must otherwise be known to accept the
selected unit actions without a new intermediate
bottleneck. The read and return capacity accounts
must be distinct, or be split into fixed read and
return reservations in a common port calendar.

For any selected cut, construct a capacitated network
from a source through its actions, read slots and
return slots to the sink. Each action has unit
ingress and connects to its eligible read slots.
A read slot has its stated read capacity and
connects only to \(\phi(r)\). Each return slot
connects to the sink with its return capacity.
Full integral flow is equivalent to an assignment.
A legal assignment supplies the paths directly.
Conversely an integral unit through an action can
leave its read slot only by the forced return, which
was already checked for that action. The assignment
therefore retains identity despite sharing the
read-slot nodes. For a common read and return port
pair and a common fixed latency, the corresponding
capacity at tick \(t\) reduces to the smaller of
the read capacity at \(t\) and return capacity at
its forced tick.

If the critical graph consists of internally disjoint
root-to-final paths, a minimum-cost extension
selects and schedules the carry simultaneously.
Start with a unit from each critical path instead of
a unit from each preselected action. At each
path-to-read edge, use the cost of the cheapest
eligible action on that path for the read and its
forced return. Recover that labeled action from the
chosen edge. Since the paths share no required
actions and the return is forced, a full minimum-cost
flow gives the least retained bytes for the target.
When critical paths share actions use the earlier
joint cut selection with the coupled eligibility
constraints; the path replacement can overcount the
work needed.

## Distinct return latencies can make an aggregate flow lie

Consider read capacity one at each of ticks zero
and one. There is one return slot at each of
ticks one and two. Action A can read only at
tick zero with latency two. Action B can read
at either tick with latency one. Thus A's only
legal pair is \((0,2)\); B's legal pairs are
\((0,1)\) and \((1,2)\). Each action is individually
feasible. A read-only assignment uses A at zero
and B at one. A return-only assignment uses A at
two and B at one. The pair constraints instead
force both to return at two because A owns
read tick zero. No joint assignment exists.

A pooled flow that allows every read slot to use
the union of possible returns also falsely succeeds:
it sends A through read zero to return one, an
edge valid solely for B. Class splitting repairs
this only if classes still contend for each
physical read slot and each flow unit keeps its
valid read/return pairing. One exact finite model
uses an integral variable for each action and
eligible pair; require one pair for each selected
action and charge both of its slots. Keep any
cross-phase capacity, label-preserving holds and
fixed latency constraints. Separate marginals or
the unlabeled union provide lower bounds but
cannot certify that plan. With a variable queue
or staging path, the relevant service action can
instead include an explicit held interval, which
consumes buffer capacity until the labeled
return occurs.

## Joint deadline and buffer test for held returns

Fix a ready time \(a_j\) and last acceptable
return slot \(d_j\) for each labeled unit record.
Let \(n_t\) records become ready at tick \(t\), and
suppose the port can return \(c_t\) records then,
after charging all competing traffic. Each ready
record is eligible for every free slot from \(a_j\)
through \(d_j\), with no address-specific exclusions
or FIFO obligation. Each record occupies one
interchangeable buffer entry while held. Once a record
becomes ready, its production cannot be slowed in
this comparison.

The deadline condition is the existing
[interval demand test](#joint-admission-against-correlated-certificate-failures):
each interval must have capacity at least the number
of records whose entire eligibility interval lies
inside it. Work-conserving earliest-deadline service
meets every deadline if any service order can. For
unit jobs, at its first departure choice that differs
from a feasible schedule, place its chosen ready
record in that slot. If the slot already had another
record, put that record in the chosen one's former
slot, which is not after the displaced record's
deadline. The displaced record was already ready
and remains eligible. If the slot was idle, move
the selected record up. Repeating proves the claim
with multiple same-tick slots ordered arbitrarily.

The same algorithm minimizes live entry count at
every cut after service, because it always uses
\(\min(c_t,q_{t-1}+n_t)\) slots. With initial
\(q_{-1}=0\), its queue obeys
\[
  q_t=\max(0,q_{t-1}+n_t-c_t)
      =\max\left(0,\max_{s\le t}\sum_{i=s}^t(n_i-c_i)\right).
\]
Any policy's recurrence can only leave more pending
records for the same arrivals and capacity. The
deadline and storage minima are thus simultaneously
attainable under the assumptions. The physical limit
depends on the order inside a tick:

- With all arrivals inserted before departures, peak
  entry use is \(\max_t(q_{t-1}+n_t)\).
- With direct bypass for immediately served arrivals
  and legal reclamation of cells read in that tick
  before other writes, peak entry use is
  \(\max_t\max(q_{t-1},q_t)\). This presumes adequate
  access bandwidth and the stated event order. Without
  such paths or ordering, the higher occupancy may
  be binding.

The distinction gives a test for assigning one extra
return unit at one tick. For the deadline require no
interval to be deficient by more than one, and choose
a tick inside every interval with a positive
deficiency. For storage with bypass and reclamation,
require \(\sum_{i=s}^t n_i-\sum_{i=s}^t c_i\le Q\)
on every \([s,t]\) for a \(Q\)-entry queue, and
apply the same one-unit repair test to its violations.
For arrival-before-return storage, the capacity sum
ends at \(t-1\) instead. A violation for \(s=t\)
cannot be repaired by any return slot, since the
whole arriving burst must first be resident.
To meet both demands use the intersection of the
eligible repair ticks from both sets of constraints.
This prices a positioned service increment, not a
uniform bandwidth increase. When deadlines or
destinations are record-specific gaps rather than
ordinary intervals, the EDF exchange and its joint
queue optimum need not hold.

## When a deadline order also minimizes held bytes

Keep the [held-return calendar](#joint-deadline-and-buffer-test-for-held-returns)
with fixed arrivals and one slot per action.
Let \(b_j>0\) be the aligned retained bytes of
record \(j\). Its chosen representation is already
valid for its reader at that width. The port gives
equal service to either width in this comparison.
With compatible ordering, meaning
\(d_i<d_j\) implies \(b_i\ge b_j\),
dispatch by earliest deadline and break ties in
favor of larger records. Whenever it serves a
pending record, that record has at least as many
bytes as any other ready record.

Starting with any feasible schedule, fix the
greedy decisions from the beginning. If the
current slot serves another record, exchange its
assignment with the greedy record's later slot.
The displaced record is already ready and has no
earlier deadline than the greedy record, so this
preserves feasibility. From this slot through the
one preceding the exchange slot the cumulative
returned bytes can only increase. After the two
departures the count is equal. Moving a record
from a later slot to an idle slot has the same
nondecreasing effect. Repeating establishes that
the rule minimizes held bytes at every cut among
feasible schedules. With no compatible ordering,
the local exchange remains a valid dominance test
when the earlier moved record is at least as wide
and has no later deadline, but a globally optimal
order need not follow from these exchanges.

### Minimum queue bytes at separate cuts need not coexist

Allow one departure in each of ticks 0, 1 and 2.
Let A have one byte, release at tick 0 and deadline
at tick 1. Let B have two bytes, release at tick 0
and deadline at tick 2. Let C have four bytes,
release at tick 1 and deadline at tick 2. Both
orders B,A,C and A,C,B meet the deadlines.
Under same-tick bypass and reuse the post-service
held profiles at ticks 0 and 1 are respectively
\((1,4)\) and \((2,2)\) bytes. One byte is
the minimum at the first cut, and two bytes at
the second. The first minimum forces B to depart
first. Then A is due at the second slot, leaving
four bytes and preventing the second minimum.
Thus a result assembled from the per-cut minima
can describe a profile no schedule attains.
Returning the largest ready record first without
deadline checks also fails: B at tick 0 and C at
tick 1 leaves A late. Equal service counts do not
avoid this conflict.

### Exact joint test with format choices

Suppose record \(j\) has finite admitted modes
\(m\) with aligned bytes \(b_{jm}\) and legal
return slots \(I_{jm}\). A mode has a valid
numeric contract and already occupies the stated
storage from its fixed ready time \(a_j\). Its
legal return set can account for a decoder ready
later, but extra staged or simultaneous raw
storage is charged separately. Select binary
\(x_{jmt}\) only for \(t\in I_{jm}\), exactly one
mode and departure per record. The service and
post-return occupancy inequalities are
\[
  \sum_{j,m}x_{jmt}\le c_t,\qquad
  \sum_{j,m,t\,:\,a_j\le\tau<t} b_{jm}x_{jmt}
       \le Q_\tau .
\]
This is necessary and sufficient for the declared
fixed unit service and fungible byte model with
direct bypass and legal reclamation. For
arrival-before-return usage replace \(\tau<t\)
by \(\tau\le t\), to count records at their
departure tick after they have arrived. Add other
live storage to the respective sides of the
capacity comparison. Physically aligned byte
weights must include headers or allocation units
that are inseparable from a record, and fungible
bytes do not imply contiguous layout. If mode
changes share an error budget at a receiving
node, constrain their joint selection against
that budget as well. If a smaller admitted mode
has the same or a larger slot set and needs
no additional charged resources, the larger
mode is dominated. A capacity gain from a format
may still disappear if the smaller mode loses a
key return slot or requires a temporary wide copy.

## Per-trace return feasibility can require future knowledge

Keep the [mixed-width unit-return model](#exact-joint-test-with-format-choices)
with direct forwarding, same-tick cell reclamation and
two bytes of post-return capacity. There is one unit
of service at each of ticks zero through three.
At tick zero both calendars have A, one byte due
at tick two, and B, two bytes due at tick three.
Their representations and deadlines are known and
unchanged. The calendars differ only in their
future arrivals:

| Continuation | Additional arrivals (tick, bytes, deadline) | Feasible return order | Post-return held bytes |
|---|---|---|---|
| X | C \((1,4,3)\), D \((2,1,2)\) | A, C, D, B | \(2,2,2,0\) |
| Y | E \((1,2,1)\), F \((1,1,3)\) | B, E, A, F | \(1,2,1,0\) |

Idling at tick zero would leave three bytes, so a
causal controller must return A or B without knowing
the continuation. In X, C must bypass at tick one
because four bytes cannot be held. D must return at
tick two. A cannot use either of those slots and
must therefore return at tick zero. In Y, E must
return at tick one. If A returned at zero, B and F
would then leave three held bytes. Hence B must
return first. The same present records and port
capacity thus admit separate offline schedules but
no common causal policy at two bytes, including any
randomized policy required to succeed on every run.

The minimum common reserve with no early observation
is three bytes. Return A first. When X becomes
visible, use the displayed X continuation, and
when Y becomes visible, return E, B, F, with
post-return held bytes \(2,3,1,0\) over that
trace. Alternatively one bit identifying X versus Y,
if causally available before the tick-zero choice,
suffices at the two-byte capacity. The example uses
no format error or uncertain deadlines. The
information gap is induced solely by hidden later
arrivals and a shared memory and service calendar.

## Price early information by feasible-action coverage

At one irrevocable decision, let \(H\) be the
finite set of continuations consistent with the
current observation. Define \(S_\omega\) as the set
of actions allowing a feasible continuation on
\(\omega\) at the declared resource budget and
quality. If the rest of the uncertainty is revealed
before any further choice, an action without new
information is sufficient exactly when it lies in
\(\bigcap_{\omega\in H}S_\omega\). A physical
observation \(\sigma\) works exactly when each of
its attainable cells \(H_z=\{\omega:\sigma(\omega)=z\}\)
has a common action. This permits many different
traces to share an observation, even if they need
different later work after observation.

For an unrestricted encoder already able to see
\(\omega\), the minimum number of observation
messages is the smallest action-set size whose
success sets \(\{\omega:a\in S_\omega\}\) cover
\(H\). Necessity follows because each decoder
message selects one action and sufficiency follows
by using the index of a covering action.
The corresponding fixed-field bit bound is the
ceiling of the base-two logarithm of that cover
size. This is an information requirement rather
than an authorization for a noncausal encoder.
A physical observer may lack the information,
may deliver it too late, or may consume the port
slot that it would have saved.

With further hidden decisions, per-trace
\(S_\omega\) are necessary but cannot certify
an entire policy. For a finite horizon, a common
history is feasible exactly when some action is
safe now on every compatible continuation and
leads to a feasible child for each possible next
observation. Include the retained records, port
history, rounding semantics and trace constraints
in the state, and check deadlines at the leaves.
This backward characterization enforces one
decision per observed history. It separates the
value of a hint from a different solution that
keeps enough capacity to preserve several
future choices without the hint.
