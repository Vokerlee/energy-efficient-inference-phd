# Composing numerical decisions with resource guarantees

[Dissertation map](README.md) · [Receiver accuracy](METHODS.md#required-information-with-delayed-readers) · [Service](SERVICE.md)

A hardware design supports a graph only if one causal execution
preserves the output contract and fits the physical resources on
every legal input. A safe encoder with an unpriced transition
and a feasible calendar for another encoder do not establish this.
The failure can be seen with one state that merges two histories
just before the controller must act.

## Joint continuation condition

At an event let $p$ be the visible physical state: slot ownership,
available credits, pending commands and time. Let $B$ be the set
of reachable true histories compatible with the controller's
retained information and observations at that event. Include past
outputs and their obligations in the history. The set $B$ is a
mathematical object for analysis. Implementations need not
enumerate it. A finite controller state and $p$ determine its
action; the controller cannot see which member of $B$ is real.

For each history $h\in B$, let $A(h,p)$ be the set of allowable
next actions including their numerical effects, earliest and latest
legal times, dependencies, and allocations. An action can wait or
obtain more information if that action itself leaves its deadlines
and capacity obligations feasible. After the same action, legal
hidden developments can split into different observed successors.
For each observation form the set of all reachable successor
histories consistent with it. Keep the affected physical state
in the observation or in the hidden history according to what the
controller can actually see.

With a finite event horizon, a state is feasible precisely when
one next action lies in
$$
\bigcap_{h\in B} A(h,p)
$$
and every possible observed successor of that action is feasible
recursively. At the terminal event, check the actual output
obligation in every remaining history. Necessity follows by
inspecting the action taken by a deterministic controller on a
shared observable state. Sufficiency follows by working backwards
and choosing a witnessing action for each reachable observable
state. When synthesizing under a finite storage cap, the transition
must go to one of the allotted representation states and account
for implementing that transition. Treating every reachable set as
an independently available state for free relaxes the synthesis
problem. The [successive-cuts note](../../notes/core/decision-memory-across-cuts.tex)
proves the corresponding consistency condition for numerical
summaries. The joint condition adds the physical action and
placement obligations.

At fixed $p$ and within the same resource model, feasibility is
downward closed under restricting $B$. A strategy for all its
members is a strategy for a subset, with no new legal successor.
An infeasible subset is therefore an exclusion certificate for
any possible merged state containing it. This observation is
useful for finding short counterexamples without enumerating every
controller. It is not a guarantee of tractable general synthesis.
If the design changes which observations are free or which
memory ranges are usable, its feasible action set needs to be
recomputed before using this monotonicity.

## Why two separate certificates can fail

Fix a decision at which a narrow completion is numerically valid
on one history but invalid on another. Suppose a wide path is
numerically valid on both, but later data in the first history
requires more wide repair work. From the same physical state this
work cannot finish by the deadline. Assume no affordable wait or
additional observation. The numerical action sets are
$\{\mathrm{narrow},\mathrm{wide}\}$ and $\{\mathrm{wide}\}$.
The physically timely sets are $\{\mathrm{narrow}\}$ and
$\{\mathrm{narrow},\mathrm{wide}\}$. Both independent intersections
are nonempty. Their witnesses are different actions, and the
joint intersection is empty. With a timely discriminator the
controller could choose narrow on the first history and wide on
the second. With guaranteed reserved wide service it could choose
wide for both. Removing both mechanisms together breaks support.

The example also gives a prediction when a new reader is added.
If that reader extends an exact operand's lease, a previously
legal narrow commit may need a retained fallback while waiting
for its next observation. If the lease consumes the slot that
made wide service timely, a formerly compatible state becomes
infeasible without changing the acceptable output sets. If the
reader can use the existing exact summary or the same live
copy, the proposed exclusion must be rechecked. This prediction
ties numerical admissibility to an explicitly identified allocation
or service witness.

## What the archive already distinguishes

The [ConvNeXt late-admission replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-19-convnext-late-admission/README.md)
is a check of the hypothesis that numerically safe histories are
also useful at the interface. At the stated strict tolerance the
ideal controller has a large saving under the wider issue gap,
but the implemented certificate does not admit a narrow row.
On the relaxed tolerance at a matched interface the eligible
fixed narrow mode matches the ideal policy. Thus the relevant
set of actions depends on both timing and quality. This replay
uses local accuracy and its timing model. It is not a verification
of the example's two history-specific action matrices on hardware.

The [Wan intake-prefix audit](https://github.com/Vokerlee/tensor-inference-experiments/blob/e23c12bbce16bcad296be3f8eb4eb75e5c58cfc2/reports/statistics/2026-12-20-ingress-release-screen/README.md#consistency-across-intakes)
shows the distinct temporal part: fitting each cut separately
can require incompatible preceding progress. The two
[family certificates](METHODS.md#certifying-choices-for-the-family)
therefore have different quantifiers. For a fixed graph, a positive
witness must carry the same physical and numerical state through
successive cuts. To exclude a device, every allowed placement
or representation must fail a necessary condition, possibly at
different cuts. Comparing only the smallest numerical record
and the smallest peak of unrelated plans can neither certify
support nor justify a compiler or ISA choice.

## Short certificates at one admission boundary

Fix a last admission boundary and the prepared layout. If a
complete menu has $k$ actions and a merged class has no common
feasible action, select one reachable history excluding each
action. At most $k$ histories suffice. The bound is sharp:
with $k$ histories, let history $j$ forbid only action $j$.
Every proper subset has a common action. Exclusion by a later
obligation requires a proof of failure of that continuation, not
just failure of one attempt.

Suppose each history's allowed actions form an interval
$[l_h,u_h]$ in a common, discrete precision order. A receiver
minimum can give $l_h$, while a service limit gives $u_h$.
Their actual interval property must be verified. For the
numerical premise see the
[precision-order analysis](../../notes/others/arithmetic/precision-order-rank-rigidity-and-panel-scope-20261215.tex).
Format-specific packing and fallback may likewise break the
service order.

The common-action test becomes $\max_h l_h\le\min_h u_h$.
Two extreme histories suffice to witness violation. An empty
interval rejects that history alone. A test using conservative
envelopes certifies only their guaranteed menu. Ruling out a
device also requires ruling out the omitted legal actions.

For nonempty intervals, the fewest abstract observation labels
equal the fewest menu indices that hit all intervals. An arbitrary
encoder can select one admissible index per history. Choose
the smallest right endpoint among uncovered intervals, mark all
intervals containing it as covered, and repeat. In any solution a
point hitting that earliest interval can be replaced by its right
endpoint without uncovering any interval the original point hit:
their left endpoints are no larger than that point and their
right endpoints are at least the chosen endpoint. This proves
greedy optimality. The triggering intervals are also pairwise
disjoint and certify the required number of labels. It remains
necessary to compute the chosen label within the physical budget
and to preserve transitions from earlier cuts.

### What changes in the archived admission decision

The [ConvNeXt observation comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-19-convnext-late-admission/README.md#when-the-oracle-learns-the-admissible-mode)
is a binary example with a different strength of evidence.
At gap eight and tolerance $1/128$, a fixed early layout with
the free exact late admission bit takes 896 ticks on the held
aggregate. Fixed execution and the free *tested* certificate bit
both take 1,927 ticks. Giving the early layout chooser the outcome
as well saves just four additional ticks. At gap one with inline
scales, even exact late information changes no selected action
in the archived optimum. A better late discriminator has a
budget to spend in the first profile only. The 1,031-tick
difference is aggregate model service, not a row deadline or a
worst-case guarantee. The records do not show a deployable
detector or a general precision order for other formats.

## What a linear realization can certify

The past-to-future Hankel block in
[Dewilde and van der Veen](../../literature/papers/1998-dewilde-time-varying-systems.md)
is the outstanding-rows matrix of the
[linear receiver model](METHODS.md#live-rank-when-a-linear-receiver-can-emit-early),
up to transpose and indexing. Fix arrivals and emissions,
zero future inputs, and retain only past input columns and
future output rows. Both constructions then compute the same
map. Its rank and a compatible linear realization are
established results. Moving from that result to an accelerator
budget requires a finite input domain, an output acceptance
set and a causal, serviced transition.

Here is a finite-domain separation with the same cut spectra.
Read $m$ independent pairs $(x_i,z_i)$ of signs, each pair
arriving together, before emitting any outputs. The two
receivers act componentwise by $5x_i$ and $3x_i+4z_i$.
The input alphabet, all cut times and the required error
$\|y-\widehat y\|_\infty\le\epsilon$ are shared. There is
no post-cut observation. Each nonzero singular value of
either past-to-future block is five, both after pair
arrivals and during output drain in coordinate order.
However the output sets of a single pair are
$\{-5,5\}$ and $\{-7,-1,1,7\}$, respectively. Define
$k$ as the number of scalar error intervals of radius
$\epsilon$ needed to cover its output set.

| Tolerance $\epsilon$ | $k$ for $5x_i$ | $k$ for $3x_i+4z_i$ |
|---|---:|---:|
| $0\le\epsilon<1$ | 2 | 4 |
| $1\le\epsilon<3$ | 2 | 3 |
| $3\le\epsilon<5$ | 2 | 2 |
| $5\le\epsilon<7$ | 1 | 2 |
| $7\le\epsilon$ | 1 | 1 |

In each case there is a scalar packing of size $k$ with
pairwise separations greater than $2\epsilon$. For the
four-level output at $1\le\epsilon<3$ take $-7,1,7$;
a cover separately represents the two extremes and groups
$-1,1$. At $3\le\epsilon<7$ the extreme points are separated
and the two pairs $\{-7,-1\}$ and $\{1,7\}$ can be covered.
The Cartesian product of the packing gives $k^m$ mutually
incompatible output vectors in the maximum norm, so at least
$\lceil m\log_2 k\rceil$ retained bits are necessary.
The product cover attains this bound abstractly by storing a
code for the tuple of scalar cover elements. The code need
not be cheap to update or decode in a fixed implementation.

Thus at error below one, the same full cut spectra allow
either $m$ or $2m$ bits, even before port constraints.
At tolerances from five up to seven, the first receiver
requires no record and the other needs $m$ bits. This is
consistent with classical realization and Hankel-norm
approximation, which use a real input model and a different
cost or error contract. A hardware comparison based on rank
or singular values must establish how the actual reachable
set intersects the receiver's directions. A claim of general
originality should be attached to a verifiable joint result
such as the [live state and port
construction](METHODS.md#a-four-vector-winograd-inverse-with-two-update-banks),
not to the real-state rank or the packing argument alone.

## Exact storage and early exchange at a two-bank join

Let two banks see independent streams $x$ and $z$ with full
finite input alphabets. The future receiver requires
$Ax+Bz$ over a finite field $\mathbb F_q$. Set
$U=\operatorname{im}A$, $V=\operatorname{im}B$,
$a=\dim U$, $b=\dim V$ and $d=\dim(U\cap V)$. The images
are independently reachable. Before a barrier the banks can
exchange at most $c_{12}$ and $c_{21}$ field symbols in the
two directions. All data-dependent observations, including
addresses, timing or the existence of a transmission, must
be represented within the stated communication budget.
At the barrier only the two records persist, with capacities
$s_1$ and $s_2$ field symbols. The decoder can see both
records, with no free access to the transcript or inputs.
The budgets in this section count symbols, independently of
the cost of encoding, transmission and reading the records.

The feasible integer budgets are exactly those satisfying
$$
s_1+s_2\ge a+b-d,\qquad
s_1+c_{12}\ge a,\qquad
s_2+c_{21}\ge b.
$$
The sum bound follows because all $q^{a+b-d}$ distinct
outputs must be recoverable from the records. For the
first directional bound fix the second input and choose
one first input for each element of $U$. The second
bank's final record is determined by its fixed input and
the transcript received from the first bank. These
transcripts have at most $q^{c_{12}}$ possible charged
values. Hence the pair consisting of the first record
and that transcript can distinguish at most
$q^{s_1+c_{12}}$ required outputs. Swap the banks for the
other directional condition. This proof applies even to
interactive exchange and nonlinear encoding with the
declared fixed alphabets and transcript bounds.

To attain the conditions, choose a common basis on
$U\cap V$, and extend it separately for the two image
spaces. Initially each bank could keep its own complete
image coordinates. Define the deficits
$e_1=(a-s_1)_+$ and $e_2=(b-s_2)_+$. If both banks
are short, $e_1+e_2\le d$ by the sum bound. Choose
disjoint shared coordinates for the deficits. For each
such coordinate, its bank sends its contribution to the
other bank, which substitutes the sum for its own
contribution. The sender drops the transmitted field.
Each bank sends precisely as many symbols as its deficit.
If only the first bank is short, the second has spare
capacity $u=s_2-b\ge0$. Merge $\max(0,e_1-u)$ of
the shared coordinates at the second bank, possible
because $e_1-u\le d$. Move the remaining deficit as
uncombined coordinates into the available spare slots.
The other one-deficit case swaps the banks. This constructs
both records with the same shared output contract; it
requires no interactive feedback.

With freely split storage and a total early-exchange
budget $c$, the optimum aggregate retention is therefore
$$
s_1+s_2=a+b-\min(d,c).
$$
No exchange requires $a+b$ fields even if a central
observer would keep just $a+b-d$. Every shared image
direction can trade one early field transfer for one saved
field. A wider link cannot shrink the record below the
joint receiver dimension; a link available only after the
barrier cannot make the early merge. The separate
directional conditions predict when relocating capacity
from one bank to the other increases the minimum exchange
even with no change in aggregate memory. This is a joint
storage and exchange statement for an exact finite join.
The ordinary real Hankel rank alone does not determine it.

**Integer residual addition has a different rate.** If the
two branches each produce a length-$m$ vector of unsigned
$w$-bit integer values, and the receiver requires the
ordinary, non-wrapping sum, no early exchange requires
$2wm$ retained bits. Fix the opposite operand for each bank:
every distinct input vector must give a different local
record. A centralized record has
$(2^{w+1}-1)^m$ possible sums and requires
$\lceil m\log_2(2^{w+1}-1)\rceil$ bits abstractly. Sending
$w$ bits for one selected coordinate before the cut and
keeping its sum in $w+1$ bits saves $w-1$ retained bits
in a fixed-width implementation. With 128 eight-bit
lanes, full early fusion sends 128 B and saves 112 B
of persistent payload across the two banks, before
any staging or added format metadata. If the recipient
cannot perform that exact addition before eviction,
count the full separate records or find another valid
mapping. Correlated branch inputs can make both statements
too pessimistic, and clipping or rounding the receiver
changes the relevant output alphabet. The result gives
a priced alternative for a residual or matrix-vector join
once its actual branch support and transfer slots have
been established.

## Composing early exchange across a tree and shared port

Consider $n$ banks with independent contributions in the
same $d$-dimensional field space $U$. The receiver needs
their exact sum. At the barrier only the bank records
persist, and the final receiver observes those records.
All bank-to-bank messages and control observations are
charged. Storage may be distributed freely among the banks.
There is no capacity constraint on temporary processing
unless explicitly included in the early service.

First use a tree of independent transfer edges. The edge
$e$ has an early budget $c_e$ symbols. Allow postorder
completion of all selected messages before the barrier.
The exact optimum aggregate record size is
$$
S=nd-\sum_e\min(c_e,d).
$$
For necessity, cut a subset $F$ of tree edges and group
banks on each connected component into a single party.
The aggregate input of each party can independently be
any value in $U$. It suffices to restrict to one varying
source in each component and fix the other sources.
For a fixed transcript of messages crossing between
components, the consistent inputs form a product set:
each next message limits only the sender's local input
given its previous messages and the fixed transcript.
Within this product each component record has to distinguish
all its remaining input values. Otherwise fix inputs in
the other components. Different contributions of the
component with the same record would give a different
required sum and an identical decoder view. Thus the
number of input tuples is bounded by the number of
transcripts times the number of joint records. With
$|F|+1$ components this gives
$$
S\ge (|F|+1)d-\sum_{e\in F}c_e.
$$
Select every edge with $c_e<d$ to obtain the claimed
lower bound. Transcripts use the stated capacities even
if the code is nonlinear or interactive. The fixed-slot
alphabet must not convey uncharged sender choices or timing.

For sufficiency choose a basis of $U$. On each edge
select $\min(c_e,d)$ different basis directions for transfer.
For each direction the selected edges form a forest.
Traverse each component toward its root using the original
tree's root orientation. Send one coordinate per selected
edge after adding all received contributions for that
coordinate, and keep only the resulting component sum
at its root. Across directions this takes one symbol
per selected edge and saves one final retained symbol
for every such transmission. The construction needs
the prescribed ordering and receiving service. A count
of available edge slots alone does not prove that the
postorder can fit before the barrier.

### A star with a shared receive port

Now let a root bank with full $d$-dimensional contribution
space receive from $m$ leaves. Leaf $i$ has an independently
reachable $d_i$-dimensional subspace of the root space.
Messages are leaf-to-root. A shared physical receive port
has named one-symbol slots before the barrier. A symbol
from leaf $i$ can use only a slot in $T_i$, at which its
content is ready and the root can apply the update in
time. Each slot can serve at most one leaf, and slot
assignments do not encode additional input information.
Let $M$ be the maximum matching cardinality from leaf
symbol units to slots, with up to $d_i$ units assigned
to leaf $i$. Then the optimal aggregate record is
$$
S=d+\sum_{i=1}^{m}d_i-M.
$$
An attaining schedule sends distinct basis directions of
each leaf in its matched slots. The root keeps the sum of
its own contribution and all sent coordinates. Each leaf
keeps only the unsent coordinates. This is valid for
different leaf subspaces because every sent direction
lies in the root output space and the root can accumulate
it without increasing the dimension of its record.

For the converse, isolate a subset $J$ of leaves and
group the other leaves with the root. Give that group
arbitrary internal communication and hold the other leaf
inputs fixed when varying the root contribution. The
group's possible contributions now have dimension $d$.
The isolated leaves have dimension $\sum_{i\in J}d_i$,
and all messages crossing the grouping use at most
$\left|\bigcup_{i\in J}T_i\right|$ distinct slots.
The same transcript and record count gives
$$
S\ge d+\sum_{i\in J}d_i-
     \left|\bigcup_{i\in J}T_i\right|.
$$
The minimum cut of the leaf-to-slot matching network
gives
$M=\min_J\bigl(\sum_{i\notin J}d_i+|\bigcup_{i\in J}T_i|\bigr)$,
which makes the best bound identical to the construction.

For two one-symbol leaves and a one-symbol root, each
edge in isolation appears to allow a full merge. If both
leaves can use only the same tick, $M=1$ and at least two
symbols survive. If one leaf gains a distinct admissible
tick, $M=2$ and only the single root sum survives. This
distinguishes adding a physically independent receive
slot from adding a second logical route to the same port.
For a tensor join, finite arithmetic and actual source
readiness must justify $d_i$ and $T_i$. When updates
themselves compete for a bank or vector operation, the
slot graph needs to enforce that service as well. A
lower bound from matching transfer slots in isolation
would then remain only a relaxation.

### Carry growth changes a maximum-matching choice

The field-valued shared-port theorem treats the receiver
record's width as unchanged by a merge. For ordinary
unsigned integer addition, suppose coordinate $j$ has a root
input and candidate early contributions. Each input $i$
independently takes every integer from zero to $B_i$.
A selected set $F$ of contributions is transferred in
admissible receive slots, and each selected value is added
to its own coordinate at the root before the barrier. The
root retains one separately sized field per coordinate.
Unselected fields stay at the leaves. There is no joint
encoding across coordinates in this storage format.

If $F_j$ denotes the selected indices for coordinate $j$,
the exact root width is
$$
w_j(F)=\left\lceil\log_2\left(1+B_{0j}
  +\sum_{i\in F_j} B_i\right)\right\rceil .
$$
Here $B_{0j}$ is the root input maximum. The formula follows
because every integer through the sum of the upper endpoints
is reachable, including intermediate sums before the barrier.
Let $w_i$ be the physical width of an unselected field,
including any padding. The minimum persistent payload for
the declared mapping is
$$
\sum_j \operatorname{align}\bigl(w_j(F)\bigr)
  +\sum_{i\notin F} w_i,
$$
where $\operatorname{align}$ rounds up to the nearest
available physical width. The alignment convention is
per field. Block-wide formats require a different cost
function. These expressions hold for a fixed worst-case
domain. A narrower dynamic record needs an observed
range certificate available before allocation, with a priced
fallback where its admission test fails.

**Equal service can give different capacity.** Take two
coordinates with unsigned eight-bit root values. Three
leaves each have an unsigned eight-bit value for each
coordinate. Each leaf has a distinct receive slot and can
send either of its two values. Both policies below use all
three slots and leave three unchanged eight-bit fields
at the leaves.

| Choice of coordinate for the three transfers | Root widths, packed bits | Aggregate packed bits | Aggregate with 8/16-bit fields |
|---|---:|---:|---:|
| All three to the first coordinate | $10+8$ | 42 | 48 |
| Two to the first, one to the second | $10+9$ | 43 | 56 |

The first root sum ranges from zero to 1,020. In the
second case the two root sums range from zero to 765 and
zero to 510. At a 48-bit aligned state budget one calendar
is feasible and the other is excluded under the same exact
numerics. Thus a maximum-cardinality matching does not
by itself select the optimal coordinate placement.
Treating each transfer as a fixed independent saving
also fails. For three unsigned one-bit values in one
coordinate including the root, merging either leaf alone
keeps the total width at three bits. Merging both reduces
it to two. The memory savings exhibit a discrete
complementarity even though the underlying sum is linear.

**An exact scheduling reduction for fixed root formats.**
Suppose all candidates use independent unsigned $w$-bit
fields, and coordinate $j$ has a reserved root field of
$W_j$ bits wide enough for its root input. Enforcing the
root format is equivalent to the integer quota
$$
|F_j|\le
\left\lfloor\frac{2^{W_j}-1-B_{0j}}{2^w-1}\right\rfloor .
$$
All selected summands are nonnegative, so any permitted
arrival order of a quota-feasible set also fits along the
way. A maximum flow finds the best schedule at these fixed
widths. Connect a source to coordinate nodes with the
quotas, coordinates to their candidate contributions with
unit capacity, contributions to admissible receive slots
with unit capacity, and slots to the sink with the physical
slot capacities. A unit of flow selects a contribution and
assigns it a slot. With all leaf fields of width $w$ and
the root widths reserved already, maximizing this flow
minimizes the total retained width. Metadata, allocation
work and any other service sharing those slots must be
charged independently or included in their availability.

For a finite menu of root width choices, minimize the
charged root widths plus the remaining leaf bits over
the width assignments and their respective flows. This is
an exact formulation for the stated mapping. Exhaustive
iteration can be costly. It explains
which numerical information the scheduler needs:
reachable ranges, conversion and alignment choices, and
whether spare accumulator bits are available through the
whole barrier. The field model's simple matching is
recovered when no fusion can increase the preallocated
root widths.

## Exact early exchange at a distributed threshold receiver

Consider independent integers $x,y\in\{0,\ldots,n-1\}$
at two banks. The required late output is
$\boldsymbol{1}\{x\ge y\}$, which also models the
threshold of an exact integer residual $x-y$. Before the
barrier only the $y$ bank can send a message, of at most
$c$ fixed bits, to the $x$ bank. The persistent records
have widths $s_x$ and $s_y$ bits. The decoder sees both
records after the barrier and does not receive the
message separately or reread either input. All input pairs
are legal and the output must be exact.

Let $P=2^{s_y}$, $Q=2^{s_x}$ and $M=2^c$. Feasibility is
equivalent to
$$
n\le \min(P,Q)+(M-1)\min(P,Q-1).
$$
A message partitions the possible $y$ values into at most
$M$ buckets. Within a fixed bucket of size $L$, the
$y$ record must distinguish all $L$ values: for any
two distinct thresholds there is an $x$ between them
that needs different answers, and the $x$ encoder
sees the same message. The $x$ record must distinguish
$L+1$ possible threshold-response profiles if the
bucket excludes zero. If it contains zero, its response
at zero is always true and the number of profiles is
$L$. Thus the bucket containing zero holds at most
$\min(P,Q)$ values and every other bucket at most
$\min(P,Q-1)$. The proof grants the decoder knowledge
of the bucket for these conditional lower bounds.

For attainment partition the values with those bucket
capacities. In each bucket define $r$ to be the number
of thresholds at most $x$ and $j$ the zero-based rank of
$y$ among the bucket's thresholds. The desired result
is $\boldsymbol{1}\{r>j\}$. If $P<Q$, all buckets have
size at most $P\le Q-1$ and the ordinary records $r,j$
already fit. If $P\ge Q$, keep the same records in the
buckets excluding zero. Their $y$ ranks range at most
from zero through $Q-2$. In the bucket with zero, store
$r-1$ on the $x$ side because $r\ge1$. Store $j-1$
on the $y$ side for a positive threshold; for threshold
zero use the unused code $Q-1$. A single decoder returns
true on that sentinel and uses the rank comparison
otherwise. The label $Q-1$ is available because $P\ge Q$
and no ordinary rank reaches it. The early message
therefore need not be retained in addition to either
record. Counts here are for fixed-width payloads and
the named direction of communication; all routing and
storage service must still be charged.

For a power-of-two domain $n=2^m$, with $m\ge1$, the
minimum aggregate retained widths are
$$
\min(s_x+s_y)=
\begin{cases}
2m,&c=0,\\
2(m-c)+1,&1\le c\le m .
\end{cases}
$$
With $1\le c\le m$, the capacity condition implies
$s_y\ge m-c$. If $s_x=m-c$ then $Q=2^{m-c}$ and
the right side is at most
$M Q-(M-1)<n$. Hence $s_x\ge m-c+1$.
Choose balanced contiguous buckets indexed by the
high $c$ bits of $y$. Given bucket base $l$ and bucket
size $L=2^{m-c}$, the $x$ record is
$\min\{L,\max(0,x-l+1)\}$, and the $y$ record is
its low $m-c$ bits. These attain the bound using a
subtraction, displacement by one, integer clipping and
a final comparison. They use the ordinary rank decoder
and do not need the sentinel case. At $c=0$ the single
bucket contains zero, and each bank must retain $m$
bits. At $c=m$ one bank knows enough to write the final
bit before the cut and the other keeps no record.

For an eight-bit operand at each bank, exchanging four
high bits in time reduces the required persistent payload
from sixteen to nine bits. This saves seven persistent
bits for four early transmitted bits under the scalar
fixed-field model. It differs from the one-bit-per-bit
saving of the [finite linear
join](#exact-storage-and-early-exchange-at-a-two-bank-join):
here both records can use an order local to the same
message partition. A byte-aligned store that allocates
one full byte to each record will not realize the
nine-bit payload saving unless it can pack fields.
The early high bits must also be captured before the
$x$ bank releases its full operand. If either operand
has another exact consumer, that output obligation must
remain satisfiable. The proof covers the exact threshold code. A full ReLU
magnitude or a differently rounded residual imposes other
output obligations.

## Range and residue messages serve different late receivers

Use the same two-bank interface as for the threshold
receiver: independently reachable integer operands
$x,y$, at most $c$ early bits from the $y$ bank, two
retained records, and a common decoder without the
early message. The receiver applies a scalar function
to $x-y$. What the message should reveal depends on
the actual function's threshold set.

### Saturating a magnitude favors interval messages

Let $y\in[0,n-1]\cap\mathbb Z$. The output is
$\operatorname{clamp}(x-y,L,H)$, with integer $H>L$
and $W=H-L$. Assume that the $x$ domain includes
$[L,n-1+H]$ so all boundaries of the receiver for
every $y$ are reachable. Write $M=2^c$ and
$P=\lceil n/M\rceil$. The exact minimum retained
widths, attained simultaneously, are
$$
s_x=\left\lceil\log_2(W+P)\right\rceil,\qquad
s_y=\left\lceil\log_2 P\right\rceil.
$$
Some message bucket contains at least $P$ distinct
$y$ values. Within a bucket with $p$ values, the
$y$ record must distinguish all $p$: fixing an
appropriate $x$ distinguishes any distinct shifts.
A specific $y$ distinguishes all adjacent edges in
$[y+L,y+H-1]$. Each such interval has $W$ integer
edges. In increasing order of distinct $y$, each
successive right endpoint advances by at least one.
The union contains at least $W+p-1$ edges, and hence
there are at least $W+p$ distinct $x$ profiles.
Both lower bounds hold inside one bucket, even if the
decoder is given the early message for the lower bound.

To attain the bounds, partition $y$ into contiguous
buckets of size at most $P$. For the bucket starting
at $l$, store $y-l$ at its bank. The $x$ bank stores
$\operatorname{clamp}(x-l,L,H+P-1)$ as an offset
within a $W+P$-element interval. Subtract the stored
$y-l$ at the decoder and apply the original clamp.
Clipping the intermediate below $L$ or above $H+P-1$
does not change that result for any legal $y-l$.
The construction needs neither the old $x$ nor the
bucket index at decoding. The contiguous message is
a worst-case optimal numerical observation for this
receiver and domain. When a physical format pads
these widths there can be space for some other
messages with the same final physical size.

### Periodic rounding favors residue messages

For a distinct receiver, set
$Q(x,y)=\lfloor(x-y)/s\rfloor$ without saturation.
Let $s,n_x,n_y$ be positive powers of two with
$s\ge2$, and use
$x\in[0,n_xs-1]$, $y\in[0,n_ys-1]$ over the
integers. For $1\le c\le\log_2 s$, put
$M=2^c$ and $R=s/M$. The jointly optimal record
widths are
$$
s_x=\log_2(n_x R)+1,\qquad
s_y=\log_2(n_y R).
$$
A bucket containing any $y$ values with residue set
$C$ in modulus $s$ distinguishes precisely the edges
of $x$ with residues $y-1\pmod{s}$ for some $y$ in
the bucket. The number of $x$ profiles is therefore
$n_x|C|+1-\boldsymbol{1}\{0\in C\}$.
This applies the [shifted threshold count](FORMAT.md#a-format-guarantee-can-replace-a-narrow-late-range)
with the sign of the late operand reversed. If the
$x$ width is only $\log_2(n_xR)$, each bucket can
cover at most $R$ residues. Any bucket with $R$ has
to contain residue zero. Across $M>1$ buckets the
union then contains at most $1+M(R-1)<s$ residues.
The missing residues contradict the full input domain.
The $y$ bound follows from a bucket of size at least
$n_yR$: any two distinct $y$ values can be
distinguished somewhere in a full input period.

For a matching implementation, the early message
selects a consecutive residue band of width $R$ with
base $a$. Write $y=sb+a+\delta$, $0\le\delta<R$.
The $y$ bank keeps $(b,\delta)$. The $x$ bank
computes $x-a=sk+u$ with $0\le u<s$, and keeps
$(k,\min(u,R-1))$. The quotient $k$ lies in
$[-1,n_x-1]$, so that the $x$ tuple uses at most
$(n_x+1)R$ states and fits in the stated width.
The common decoder outputs
$$
k-b-\boldsymbol{1}\{\min(u,R-1)<\delta\}.
$$
The clipping of $u$ preserves the comparison with
every feasible $\delta$. All information needed
about the early phase-band base is already folded
into the stored quotient. At $c=0$ both records
must distinguish the complete input alphabets.

With $n_x=n_y=s=256$, the two arguments have 16
bits each. Four early bits for a residue band yield
13 and 12 retained bits. Revealing the four high
bits of the full late value still gives 12 retained
bits at the $y$ bank, but each such numerical
interval contains every residue modulo 256. It
forces 16 bits at the $x$ bank. The same number
of early bits thus gives a strictly better common
record when it describes the part of the operand
that moves the receiver's thresholds. This is a
choice about a finite output contract and a fixed
one-way link. A physically padded layout may hide
the reduction, and subsequent saturation or a
different rounding rule requires redoing the
threshold and packing tests.

### A common record before the late receiver is selected

Suppose the decoder later selects either of the two
receivers above, but the writer and its early descriptor
producer do not yet know the selection. Both receivers
remain feasible for every pair of inputs. Use exact
operations, $s=256$, $W=4096$ and a four-bit one-way
message. The domains and outputs are
$$
\begin{aligned}
0&\le x<512s, & 0&\le y<256s,\\
Q_1(x,y)&=\operatorname{clamp}(x-y,0,W),&
Q_2(x,y)&=\left\lfloor(x-y)/s\right\rfloor.
\end{aligned}
$$
Under the two separate receiver contracts the previous
results give $(s_x,s_y)=(13,12)$ for $Q_1$ and
$(14,12)$ for $Q_2$. With the receiver choice unresolved,
the exact minimum is $(16,12)$. This is a joint lower
bound even for an arbitrary four-bit partition of $y$
and a common decoder that is granted knowledge of its
bucket.

For necessity some bucket contains $p\ge4096$ distinct
$y$ values. Write $r\ge1$ for the number of residues
modulo $s$ represented in that bucket. The floor
receiver distinguishes at least $512r-1$ adjacent
$x$ edges. The clamp distinguishes all edges in
the union of intervals $[y,y+W-1]$ for the same
bucket. These intervals are entirely in the $x$ domain.
Group their union into disjoint contiguous components.
A component whose intervals start at $p_j$ values of
$y$ has a span of start values of length $L_j$.
Since only $r$ residues can occur, any interval of
length $L_j$ can contain at most
$r\lceil L_j/s\rceil$ start values. Hence
$L_j\ge s(p_j/r-1)$. The component length is
$L_j+W-1$. Every interval of that length has at
least $\lfloor(L_j+W-1)/s\rfloor$ points of each
residue. For $W\ge2s+1$ this count is at least
$p_j/r$. At least $(s-r)p_j/r$ of its clamp edges
are thus absent from the floor edge set. Summing
over components and adding the class at the start
of the ordered domain, the number of $x$ profiles
for the common record is at least
$$
512r+(s-r)p/r
\;\ge\; 512r+\frac{256\cdot4096}{r}-4096
\;\ge\;2\sqrt{512\cdot256\cdot4096}-4096
\;>\;2^{15}.
$$
The second step uses $r\le s$ and $p\ge4096$.
The third uses arithmetic-geometric mean. The largest
bucket also needs at least 12 bits on the $y$ side,
because both prescribed output maps distinguish its
distinct $y$ values for some legal $x$.

For a matching implementation, split the eight-bit
quotient and eight-bit residue of $y$ into blocks of
64. Reveal the two block indices, each made of two
bits, before writing either record. With index
$u$ for the quotient block and $v$ for the residue
block, set $\ell=256\cdot64u+64v$. Retain
$y'=y-\ell=256q+r_y$, where $q,r_y\in[0,63]$.
This has a 12-bit representation. Let $x'=x-\ell$.
Both receivers now depend on $x'-y'$ and never need
$\ell$ after writing. Across all descriptors
$x'\in[-49344,131071]$, and $y'$ always lies in
the same product of a 64-element quotient interval
and a 64-element residue interval.

Build one ordered record for $x'$ over that domain,
distinguishing adjacent values only where some $y'$
changes either exact receiver output. The floor
receiver uses 64 periodic edge residues and hence
at most $705\cdot64=45120$ edges across this domain.
The clamp edges lie entirely in
$[0,16191+4095]$, at most 20,287 edges. There are
at most $45120+20287+1=65408$ common classes, so
a single 16-bit class index suffices. Decode through
a representative in the class, the retained $y'$ and
the chosen receiver. The class table can be defined
by periodic edge counts outside one contiguous
clamp interval and by dense edges inside it. The
construction proves the bit budget, independently of
whether rank and inverse-rank operations for that
table meet a particular port calendar.

The mode-agnostic payload is therefore 28 bits. Both
separate optima, 25 and 26 bits, are below it even
though the early message has equal length in all
comparisons. Early knowledge of which vector receiver
will run can change the best metadata operation and
the retained record width simultaneously. When
physical allocation rounds all three cases to the
same pair of fields, this particular distinction
does not by itself change peak capacity. At a finer
packing grain it gives a quantitative target for
either earlier receiver selection or a common codec.

## Exact common convolution state from required differences

Consider a finite patch of independent integer input
values, each from an interval of $m$ consecutive values.
A later choice selects an exact linear receiver. Suppose
every receiver output can be recovered from a fixed set
of differences $x_u-x_v$, and that the family of
receivers together distinguishes every difference in
that set. These are conditions on the outputs, not on
whether the lowering uses im2col, Winograd or direct
vector operations. A sufficient way to check both
conditions is that the stacked rows of all receiver
maps span the same row space as the oriented incidence
rows of the difference graph.

Make an undirected graph of the required difference
edges and let its component sizes be $n_j$. Two legal
patches have the same possible receiver outputs exactly
when their values differ by a constant on each component.
For connected vertices this follows by summing
differences along a path. Conversely a constant shift
changes no edge. Each equivalence class has a canonical
representative obtained by subtracting its component's
minimum from all entries. A component of size $n_j$
then has precisely
$$
m^{n_j}-(m-1)^{n_j}
$$
possible normalized records: each component value is in
$[0,m-1]$ and at least one is zero. Every such record is
reachable by adding the lower endpoint of the original
interval. The exact fixed-bit lower bound for all the
components is
$$
\left\lceil \log_2\prod_j
       \bigl(m^{n_j}-(m-1)^{n_j}\bigr)\right\rceil .
$$
Labeling these tuples attains the bound abstractly. If
$m=2^B$, a simple physical code on a size-$n_j$
component stores the index of its first minimum and
the remaining $n_j-1$ differences from the minimum.
It costs $\lceil\log_2 n_j\rceil+(n_j-1)B$ bits and
requires a minimum selection and integer subtractions.
The index can be shared across channels only if their
minimum locations are guaranteed to agree.

### Unknown axis of a later separable convolution

Let a single signed eight-bit $4\times4$ patch feed
one of four possible valid $3\times3$ convolutions.
Two use the vertical filter $(1,0,-1)$ with either
the first or last horizontal endpoint as a selector.
The other two use $(1,0,-1)$ horizontally with either
vertical endpoint selector. The choice is revealed
after the checkpoint. Each output is an exact signed
difference. Across the four choices the outputs are
all the vertical and horizontal step-two differences
inside the patch. The difference graph therefore has
four components, corresponding to row and column
parities, with four values in each component.

If the axis is known in time, one needs just the
eight independent pair differences along that axis.
Each has 511 possible values. The exact width is
72 bits for the patch, attainable using eight
nine-bit signed fields. If the axis is unknown,
there are $(256^4-255^4)^4$ distinguishable patch
classes, whose fixed width is 104 bits. Indeed the
factor for one component exceeds
$2^{26}(1-1/128)$ and is below $2^{26}$; its fourth
power lies strictly between $2^{103}$ and $2^{104}$.
The simple first-minimum codec needs two index bits
and three eight-bit normalized entries per component,
attaining 104 bits. It preserves all the required
differences without reconstructing the unknown
constant. The raw patch needs 128 bits. The two
known-axis records each need less space, but either
one alone can drop distinctions required by the
other axis. The sum of both separate record sizes
overcounts the shared information in their union.

The same carrier is sufficient if the late filters
are arbitrary linear combinations of the specified
difference receivers, as long as their required
numeric contract permits computing the outputs from
those differences. Its exact worst-case bound holds
if those endpoint cases remain in the family. For
integer arithmetic on this patch the eight-bit
normalized entries and signed differences can be
handled without overflow in a sufficiently wide
accumulator. Replacing a rounded direct or
Winograd path requires its own equality or tolerance
proof. For arbitrary endpoint impulse filters on
both axes the family can instead recover every
source pixel, so the exact raw capacity returns.
A proof for shared zero-sum filters is not a
guarantee for generic dense kernels.

### Overlapping windows can erase the finite reduction

If all valid positions on a larger activation map
are legal and use the same receiver family, the
difference graph need not factor into independent
$4\times4$ tiles. On a $64\times64$ map the valid
outputs generate each horizontal and vertical
step-two edge. There are four connected parity
components with 1,024 values each. Under the
same independent eight-bit input domain and a
single full-map checkpoint, the information
savings from dropping one offset per component
are less than one bit. Indeed
$(255/256)^{1024}<\exp(-4)<1/16$, so the fraction
of distinguishable states compared to the full
raw alphabet is greater than
$(15/16)^4>1/2$. The exact fixed-width record for
the entire map therefore still needs the raw
number of bits. This is a finite-alphabet result
even though the real linear rank drops by four.

A row- or tile-streamed system can have another
frontier, since it may have already emitted
some of those differences or guaranteed a known
anchor to a later consumer. Use the actual live
edges and independently reachable values at
that cut. Reserving 104 bits for every tile
independently would neither characterize the
shared full-map state nor certify release of the
overlapping backing source. The physical case
also pays minimum selection, normalization and
the required last reads of any still-unconverted
tile values.

### A supplied anchor and an additional anchor reader have opposite effects

Consider one connected component of the difference graph
with $n$ values $x_i\in\{0,\ldots,m-1\}$, independent
before conditioning on the anchor. Its late receiver
must determine all the required differences. The
decoder also receives an interval of $k$ consecutive
possible values for $x_1$. All other values remain
independently reachable, and $k\ge1$. Assume the
writer can compute the interval label from its input
or sees it by the write deadline. The label is
available to the decoder by the receiving deadline.
Its production, transport and storage are charged
as side information.

The exact conditional number of difference records is
$$
m^{n-1}+(k-1)\bigl(m^{n-1}-(m-1)^{n-1}\bigr).
$$
A set of differences is represented by
$d_i=x_i-x_1$ for $i\ne1$. For a fixed anchor $a$,
the possible vectors $d$ form the cube
$[-a,m-1-a]^{n-1}$ of integer points. Increase $a$
through its allowed interval, one unit at a time.
Each new cube intersects the union of preceding
cubes exactly in its intersection with the
immediately preceding cube. To see this, any point
also belonging to an earlier cube lies above that
cube's lower bound, which is at least the previous
cube's lower bound. It also lies below the current
upper bound, which is below the previous upper
bound. The overlap therefore has $(m-1)^{n-1}$
points, proving the count. Different vectors of
anchor-relative differences have different required
edge outputs since the component is connected.

An attaining abstract code ranks the cubes in this
order and counts only newly introduced points. The
first cube uses a base-$m$ rank. A later cube's new
points have some coordinate on its newly introduced
lower face. They can be ranked using the cube
address with at least one zero coordinate, excluding
the all-positive subcube. Choose the first cube
containing the difference vector and its index
there; the inverse code uses the same interval.
At $k=1$ the result reduces to $m^{n-1}$ states,
and raw storage of the other $n-1$ values is enough
because the exact anchor arrives separately. At
$k=m$ it recovers the unconditioned component
count $m^n-(m-1)^n$.

Requiring an absolute anchor value as an additional
output changes the conditional minimum to
$k m^{n-1}$. Differences and an absolute value at
any vertex together determine the component; with
the interval label given there are exactly
$k m^{n-1}$ possible input vectors. Raw non-anchor
values plus the anchor offset in its interval attain
this count. The distinction applies even when the
later mode selects either the differences or the
absolute anchor as its output. Before the selector
is known, the common record must support both
requirements. Supplying the exact anchor instead
allows its absolute output without any additional
retained bits. If the writer cannot identify the
late interval, another common code for the possible
observations is needed; conditional ranks alone are
then insufficient.

For a four-vertex eight-bit component the fixed
widths are:

| Late anchor information | Differences required | Differences and absolute anchor required |
|---|---:|---:|
| None | 26 bits | 32 bits |
| A known 16-value interval | 25 bits | 28 bits |
| Exact anchor | 24 bits | 24 bits |

The 16-value interval column counts assume the
conditional record has access to that interval as
specified. If it costs four additional stored bits
and is not supplied on an already available path,
the total resource comparison changes. Likewise
a byte-aligned destination can hide the difference
between 25 and 28 payload bits. The anchor must be
captured before the receiver reads the compressed
record, and any extra lifetime imposed on an
otherwise shared source needs a reservation. The
[same-source normalization
example](ARCHITECTURE.md#when-a-late-normalized-value-can-replace-shortcut-storage)
uses the same distinction between observing a lost
direction and owing that direction to another reader.
A late value from a different branch does not
automatically supply it.

## Frontier state and reads of previously emitted differences

Let vertices of a graph carry independent $B$-bit integer
values. Every edge requires the exact difference of its
endpoint values. A fixed vertex arrival order determines
a cut: $P$ has arrived and the other vertices have not.
An edge entirely in $P$ has already been emitted. Set
$F=\{v\in P : v\text{ has a neighbor outside }P\}$.
These frontier vertices have outstanding future outputs.
The record can retain arbitrary bits about $P$. It
cannot reread source values. It may read a fixed set
$H$ of already-emitted edges inside $P$ before it has
to use the frontier. The same eligible set and service
are available for all inputs. Its addresses and
contents are charged. Every replayed difference is
exact in the same integer unit.

Let $c_F(H)$ be the number of connected components of
$(P,H)$ incident to $F$, counting isolated frontier
vertices. Then the exact worst-case number of retained
bits is
$$
B\,c_F(H).
$$
For a lower bound take the legal transcript in which
every replayed difference is zero. Each component
meeting $F$ can have an independent common value.
Different choices are distinguishable by some future
edge and a shared assignment to the future vertices.
Thus even arbitrary joint coding of the source state
needs $B$ bits per active component. For sufficiency
save one $B$-bit anchor in each such component and
reconstruct any required frontier value by telescoping
the replayed differences along a path. Edges not on
used paths can be dropped, and the decode work, reads
and lifetimes of the anchor and observations must be
paid. With no replay this is exactly $B|F|$. With
a given nonzero transcript a component's legal shift
alphabet can be smaller, but that cannot improve the
worst-case count without excluding the zero transcript.

### Reads between frontier vertices and reads through old vertices

If all eligible replay edges have both endpoints in
$F$, a budget of $r$ unit edge reads yields
$$
B\max\{c(G_F), |F|-r\}
$$
retained bits, where $G_F$ is the graph of eligible
edges on $F$. Every edge reduces the active component
count by at most one. A spanning forest of the eligible
graph reaches the connectivity limit and any prefix
of that forest realizes the intermediate reductions.
Thus the count is exact when any selected reads can
feasibly be delivered in the declared window.

If paths are allowed through earlier vertices outside
$F$, a unit read need not save an anchor. After removing
cycles and nonfrontier leaves, a chosen forest with
$e$ replay edges and $u$ nonfrontier vertices saves
exactly $e-u$ anchors. Include isolated frontier vertices
in the forest; in each active component the edge
count is the number of vertices minus one. For example
two frontier values can be joined by an earlier emitted
direct difference, costing one read and leaving one
anchor. If the only available relation is a two-edge
path through a vertex with no future edge, one read
leaves both anchors and two reads are needed to save
one. The relevant control is a forest joining frontier
vertices under the service budget, rather than a count
of historical outputs. Deadlines or shared-bank conflicts
can further prohibit a forest even when its edge count
fits. The result here fixes the chosen replay edges and
does not assert optimality against adaptive queries.

### An overlapping spatial map has a different live cut

For the
[step-two convolution differences](#unknown-axis-of-a-later-separable-convolution)
consider a row-major traversal of a 64-wide map,
cut after a complete row with at least two rows
on both sides. The previous two rows comprise the
128 frontier positions. All horizontal step-two
differences in those rows have already been emitted.
If precisely those differences are eligible for
replay, their graph on the frontier has four
paths of 32 vertices. The exact retained state is
$B\max(4,128-r)$ with $r$ eligible reads. For
$B=8$, replay of all 124 path edges uses four
one-byte anchors. With no replay the record is
128 B. The reduced holding capacity is purchased
by reading 124 signed nine-bit differences, at
least 140 B with tight packing. The emitted
differences must already have been accessible at
the correct interface; creating and storing
another archive copy solely for recovery is a
different cost. Thus the same overlap that erases
the full-map quotient gain can give a live-cut
tradeoff, with a priced read path.

The construction applies at a fixed cut. Carrying
it through multiple cuts still requires a legal
transition when a frontier component changes:
the chosen anchor may stop being a future source
even though later restoration needs it. Adapting
the forest or moving the anchor cannot silently
reread values that were released at a previous
cut. The
[joint continuation condition](#joint-continuation-condition)
governs that additional compositional requirement.

### Transitions between frontier anchor records

The minimum state at a cut does not say whether the
anchors can be replaced at the following cut. Consider an
old record containing $a$ exact anchors in a pool of
equal-sized slots. At a transition the graph $H$ comprises
the exact difference values actually available by the
next write deadline. They can come from eligible replay
or from already scheduled forward service. In addition
to the old anchors, some newly arrived values may be
directly visible from an input latch or another reserved
source. Call all those exact values the seeds. A new
record requires $b$ specified anchor values. Assume the
old anchor values and the named observations are the
entire view supporting this transition.

The new record is recoverable for every legal full-domain
input exactly when every requested anchor is in a
component of $H$ containing a seed. Sufficiency follows
by evaluating a signed edge path from a seed to each
requested value. For necessity, if an unseeded component
contains a requested value, compare two inputs that
differ by a common unit shift there. Choose the values
away from the range boundary so that both inputs are
legal. Observed differences stay the same and all seeds
stay fixed. No transition can return both required
anchor values from the same observation. This uses
independent source ranges with at least two distinct
values and no other constraint that fixes the component
offset. For a restricted domain, the correct criterion
is constancy on its remaining observation fibers.

There is an in-place allocation bound when slots are
interchangeable, there are no other pending readers of
the old anchors, and the paths can be evaluated serially
with one working latch. New seeds are in separately
charged staging. Assign each requested anchor to one
accessible seed, discarding old seeds with no assignment.
For an old seed assigned $j\ge1$ targets, form $j-1$
targets in free slots and replace the old seed with the
last target after its final capture. For an external
seed, allocate each target using a free slot. Over
this procedure the number of occupied pool slots
never exceeds $\max(a,b)$: after initial discards
each seed group increases occupancy monotonically
towards the final count. The path latch helps
separate reading the old value from overwriting its old
address. Exact additions along a path and the capture
of its edge differences are work that must be paid.
The storage theorem alone gives no deadline guarantee,
and a fixed address permutation or a bank that
cannot read before writing requires a placement check.

When several new targets can share path prefixes, it
may be possible to read a difference only once and
reuse its partial reconstruction. The serial
construction needs no such assumption. If the
available service supports at most one read of a
particular edge and it is needed by several paths,
reserve an admissible stored observation or a shared
partial value, or show that the evaluation order
satisfies all consumers without reusing the slot
prematurely. This is precisely where a
[last-reader ownership rule](ARCHITECTURE.md#candidate-hardware-and-compiler-choice)
can change the feasible allocation. It cannot replace
a missing absolute seed.

**Two small cut minima can be incompatible.** Take two
independent $B$-bit values $u,v$. A first cut exposes
the difference $u-v$ for a bounded phase and one anchor
suffices to represent the pair during that phase. Later
the difference is no longer available, and a
data-dependent branch asks for exactly one of $u$ or
$v$. After the branch is known one anchor still
suffices for each branch. If the branch is revealed
only after the difference expires and both raw values
are discarded, any common retained record at that
expiry must have at least $2B$ bits. To see this,
any distinct pair differs in at least one requested
value, and the same branch can request that value
for both histories. Earlier observation of the
difference at the encoder does not lower this bound
if it is not also observable from the retained
state at the later event. Keeping one anchor works
if the branch is revealed in time to replace the
anchor using the difference, or if the difference
remains readable up to the transition. In the latter
case the extra lifetime and read belong in the resource
comparison. This explains a strict gap between the
individual cut minima and a common causal schedule.

## Exact reconstruction with out-of-order modular differences

Let a rooted tree relate old $B$-bit integer values.
The interface supplies the root value once and the
oriented differences on tree edges, each once and in
any order. Each difference is reduced modulo
$M=2^B$ on this interface. The receiver eventually
needs exact values at selected target vertices. Work
over $\mathbb Z/M\mathbb Z$ during reconstruction and
interpret each complete target code in the original
signed or unsigned $B$-bit representation. The root
code together with all tree differences is a bijection
on the full product of vertex codes: starting at the
root, recover each child by adding its difference.
Thus the supplied codes can independently take any
residue. This does not assume that the full signed
differences or other side channels are visible.

At a cut, delete the edges whose differences have
already arrived, leaving connected components of
*unreceived* edges. A target's partial residue is the
root value, if received, plus every received oriented
difference along its root path. In each remaining
component all its targets share that partial residue.
Let $q$ count components meeting at least one pending
target. If the root value has not arrived and the
root component meets a pending target, exclude that
component from $q$ because its partial residue is
known to be zero. The exact record minimum is $Bq$
bits.

To prove necessity, contract all unreceived edges.
The received differences are independent differences
on the resulting tree. Its component partial values
can vary independently, except for the root's
prescribed zero before receiving its value. This is
the same tree-coordinate bijection applied to the
contracted tree. Give both compared histories the
same future differences and root value if pending.
A pair of distinct pending component residues gives
a distinct final target value in some lane. Thus the
possible tuple has exactly $M^q$ distinguishable
states. Sufficiency follows by saving one modular
partial residue per counted component. Future
uncertainty about edge directions or target sets
requires preserving the classes appropriate to
every admitted continuation.

When an edge arrives, its old component splits into
a parent and a child part. The parent part keeps
its partial residue. The child part adds the received
difference. Only parts with pending targets need
a record. If both parts need one, use the old slot
for the parent and write one new sum for the child.
If only the child does, update the existing slot,
or initialize a slot when splitting the implicit
zero component. This gives one modular addition
per received edge that affects a pending target.
The addition result can be emitted immediately if
its final target is ready then. Each edge can
therefore be processed with its exact contribution
without waiting for a full absolute path. A late
root code adds a common offset to all pending
components. Charging these writes explicitly
attains the count. Keeping a separate shared
offset and adding it on output is another legal
placement, with its own offset field and output
service.

**Time and numeric contract.** An exact target value
can be emitted only after its whole root path and
the root code are observed under this interface.
Any unseen path code can still change the result.
For instance, on a two-edge path with an eight-bit
root value 250, the far-edge residue 10 can arrive
before the near-edge residue 8. The record for the
final target is first $250+10\equiv4\pmod{256}$,
then $4+8\equiv12\pmod{256}$. Only the last value is
the required target. An absolute traversal would
first need the near edge or would have to hold the
unresolved far difference separately. The modular
method uses one field for this target and consumes
both observations in their arrival order. If another
output requires the root or the intermediate vertex
in the meantime, its pending obligation must remain
in the component count. An unready modular partial
cannot serve such an absolute reader.

This is a way to remove a traversal order constraint
without changing the final exact integer outputs.
The transition uses wrapping addition on a
difference representation. Saturating addition on
these intermediates would change the example's
answer. A wide nonwrapping path can implement the
same calculation if it has enough range and reduces
to the final $B$-bit code. An actual schedule must
still price the source event, component split,
slot assignment, addition and output capture. With
a selected tree inside a graph containing cycles,
it prices that tree alone. It does not exclude
cheaper encodings that use extra edge observations.

### Cycles, minimum cut state and earliest absolute outputs

Let $G$ be a connected graph of exact modular
differences with a fixed, distinct arrival order
on its edges. There is one separately supplied
root value, observed once. Vertex values range
independently over all $B$-bit codes. As in the
tree model, the receiver observes no extra
absolute values and must compute specified
absolute target values. First require outputs
only at the terminal event.

At a cut let $G_+$ contain all *future* edges and
all vertices. Let $q$ count its components
meeting a still required target. Exclude its
root component when it meets a target and the
root value is itself a future observation.
Every exact record needs at least $Bq$ bits.
Fix all future differences to zero and, if the
root value is still pending, fix it to zero.
Within a future component all its vertices are
then equal. Their common values can vary
independently across the components, except for
the pinned root component. Two different choices
at target components must have different records.
This works with cycles and arbitrary state codes.

One compiler choice attains this bound at every
cut. Process the edges in reverse arrival order
and select an edge if it joins different current
components. The resulting spanning tree
preserves the components of every suffix of the
observation calendar. In fact, a rejected edge
already has a selected path within the processed
suffix connecting its endpoints. Therefore the
[modular tree record](#exact-reconstruction-with-out-of-order-modular-differences)
operating on that single tree has the same $q$
as the lower bound for the full graph at every
cut. Its split updates can be executed in forward
arrival order. No change of tree is needed as
the data advance. The construction certifies the
minimum retained bits. It does not imply that
every rejected observation can be removed from
the complete workload's traffic, since another
reader may need it.

**Earliest-output obligations involve the past.**
An absolute value can be reconstructed as soon
as the root value is visible and the target
belongs to the root component of the graph of
*arrived* edges. If these conditions hold, sum
differences along a path. If the component is
unseeded, shifting it by one residue preserves
all arrived differences and the known root while
changing the target, so exact output is impossible
at that time. A forward greedy spanning tree
preserves every arrived-edge component partition
and attains the same earliest availability when
the difference reads and additions can be
serviced. The reverse tree need not attain those
dates. For a triangle with root $u$ and arrival
order $uv$, $vw$, then $uw$, the full graph can
output $w$ after the second observation. The
reverse tree uses $vw$ and $uw$ and cannot output
$w$ until the third. The early tree uses $uv$ and
$vw$ but lacks the two-edge suffix that makes
the terminal-output record bound small at the
earlier cut.

There is a sharp structural separation with
distinct edge times. A single spanning tree
preserves the component partitions of every
prefix and every suffix exactly when the original
connected graph is already a tree. For an
omitted edge, preserving its prefix forces
its endpoints to be connected by earlier tree
edges; preserving its suffix forces them to be
connected by later tree edges. The unique path
in the tree cannot satisfy both. This necessity
concerns preservation of all component partitions.
A specific subset of targets or later output
deadlines can admit a smaller observation set.

More generally the union of the forward and
reverse greedy trees is the smallest fixed edge
set preserving both sets of partitions. Every
edge chosen by the forward pass is the unique
arrival connecting two components of the
immediately previous full prefix, so it is
required by that prefix transition. Every edge
chosen by the reverse pass has the dual
property for the suffix. Their union includes
all such necessary edges and is sufficient,
with at most $2(|V|-1)$ observations. This is
a certificate about available information for
each direction of the calendar. Actual joint
retention and early emissions require a common
update construction and sufficient service.
Preserving both sampled partition profiles does
not certify that their separately optimized
records or transfer calendars can be merged.

### One retained record across output deadlines

Let $X\in\mathbb F_q^n$ be arbitrary. At a fixed cut an
encoder sees only $PX$ and writes one record. At deadline
$j$, the decoder has this record and the observations
$F_jX$. The row spaces of $F_j$ are nested in deadline
order. It must return $L_jX$ exactly. The decoder may
reuse earlier outputs. All matrices and the deadline
order are fixed and known.

Exact recovery is possible precisely when every row
of $L_j$ belongs to the row span of $[P;F_j]$ at its
deadline. Otherwise two inputs give the same entire
past and all observations by that deadline but
different outputs. When recovery is possible, set
$K_j=\ker F_j\cap\bigcap_{i<j}\ker L_i$ and
$d_j=\operatorname{rank}(L_j|_{K_j})$. The smallest
record has $q^{\sum_j d_j}$ possible values and needs
$\lceil(\sum_j d_j)\log_2 q\rceil$ bits.

**Construction.** For deadline $j$, choose $d_j$ rows
of $L_j$ forming a basis modulo the span of $F_j$ and
the earlier output rows. Split each chosen row into a
row in the span of $P$ plus a row in the span of $F_j$.
Store the evaluation of the past part. At the deadline
add the known future part, then reconstruct the
remaining rows from the chosen rows, current
observations and earlier outputs.

**Lower bound.** For each $j$, choose a subspace
$D_j\subseteq K_j$ of dimension $d_j$ on which
$L_j$ is injective. Consider the sums $\sum_j v_j$
with $v_j\in D_j$. For two tuples, let $j$ be the
first differing index. Differences at later indices
belong to $\ker F_j$ by nesting, and to $\ker L_j$
by construction. Thus the two sums have identical
observations at deadline $j$ and different $L_jX$.
In particular the sums are distinct, and the tuples
must give distinct records. The argument includes
nonlinear encoders and decoders.

**Modular difference graphs.** For arbitrary vertex
codes in $\mathbb Z/2^B\mathbb Z$, add a vertex with
known code zero and represent a raw-code observation
as an edge to it. Past and deadline-available future
edges together must connect each absolute target to
zero. Process targets in deadline order. Count one
new anchor when the component of the target in the
current future graph contains neither zero nor an
earlier target. The minimum common record is $B$
bits per new anchor. To construct it, for each new
anchor choose a path to zero in the combined graph
and store the sum of its past edge terms. Other
targets follow a future-only path to a known output
or zero. For the lower bound, the components at the
times they are counted as new anchors are disjoint.
Assign an independent uniform offset to the vertices
of each such component, with code zero elsewhere.
At the first anchor where two assignments differ,
offset changes of later anchors are constant on
every component of the current future graph. Hence
the future differences coincide at that deadline
while the absolute target differs. This proves the
bound over the modular ring without field rank.

For example, absolute codes of two vertices are
observed before the cut and are due at two different
deadlines. If the edge giving their difference arrives
by the second deadline, one stored code suffices. If
that observation arrives later, two are needed even
though each target separately needs one and the final
receiver can recover both from one once the edge
arrives. Moving one observation across a deadline can
therefore change the storage requirement without
changing the arithmetic or the final observation set.

This construction prices the common cut record.
It assumes access to earlier outputs or their
recomputation and leaves the cost of computing,
writing and decoding the record to the execution
schedule. The exact alphabet bound alone gives no
guarantee that one sequence of state updates attains
such minima simultaneously at successive cuts.

### Sequential minimum state and persistent slots

For finite-field linear receivers, the single-cut
minima above are simultaneously attainable when
state updates can perform arbitrary linear operations
and incoming observations are known in a fixed order.
This claim concerns payload across event boundaries.
Temporary storage, arithmetic and port service within
an update are accounted for separately.

Take a cut immediately after servicing its due outputs.
Use $F_{t,j}$ for observations after cut $t$ and by a
remaining deadline $j$. Outputs issued by cut $t$
need not remain accessible. Let $S_tX$ be the linear
state produced by the one-cut construction. For each
remaining receiver, its rows belong to the span of
$[S_t;F_{t,j}]$: this follows by substituting the
earlier output formulas in deadline order. If $EX$
is the next batch of observations, any receiver due
at that event is therefore recoverable from $[S_t;E]$.
For any later receiver, $F_{t,j}$ is the combination
of $E$ and $F_{t+1,j}$, so that receiver is feasible
using $[S_t;E]$ in place of its full raw past. Apply
the one-cut construction again with this smaller
encoder input. Its optimum depends only on the
remaining receivers and the future observations.
By induction, the resulting protocol reaches the
lower bound at every cut. This proof assumes an
offline-known observation and deadline calendar, not
that the future observed values are available early.

**Retaining existing physical slots.** Now fix the
incoming state coordinates and assume each slot holds
one field symbol. At an update, keeping an old slot
in place requires no write. Any changed or newly
allocated slot costs one write. For a chosen subset
of $s$ unchanged slots, let $A$ contain their rows.
Every later decoder may use $AX$ as an observation.
For each remaining deadline, let $T_j$ be the row span
of the future observations together with all earlier
remaining output rows, and let $U_j=T_j+\operatorname{row}L_j$.
By the one-cut result, the minimum number of writes
outside the chosen slots is exactly
$D(A)=\sum_j(\dim(U_j+\operatorname{row}A)-\dim(T_j+\operatorname{row}A))$.
The encoder can form the additional state from the
old slots and the new batch. Charge for reading the
unchanged slots and computing the replacement
coordinates separately.

If the payload limit is $H$ symbols, the fixed-layout
update can meet it with $W$ writes exactly when there
is a subset of old slots satisfying both
$s+D(A)\le H$ and $D(A)\le W$. Necessity follows by
taking the actually unchanged slots in any valid
update and applying the one-cut lower bound to the
rest. Sufficiency follows by preserving those slots
and constructing the remaining fields. In particular,
if $H=D(0)$, a subset can be kept precisely when its
$s$ slots together remove $s$ new symbols from the
required record. This local criterion makes no claim
about a globally optimal choice of layout.

For example, just after the earlier output $(x,y)$
has been issued and is no longer readable, the only
remaining output is $x+y$ with no future observation.
If the old slots hold $x$ and $y$, a one-slot payload
requires a new write. Keeping either coordinate
still requires one extra symbol. If instead the old
slots hold $x+y$ and $x$, the earlier output remains
recoverable and the later one requires no write.
Thus the same exact payload bound and deadline order
admit different write requirements under fixed slot
layouts. A compiler permitting the second encoding
can trade a read or write bottleneck at a later event
against the cost of forming that coordinate earlier.

### Simultaneous bases and a write-port test

Let $S_0,\ldots,S_T$ be prescribed feasible linear state
row spaces in one ambient space. A slot stores one basis
coordinate. Assume fungible slots with capacity at least
$\max_t\dim S_t$ and no requirement to use a given basis.
The minimum number of writes at transition $t$ is
$\dim S_{t+1}-\dim(S_t\cap S_{t+1})$, and one layout
over the whole chain attains every such minimum.
Initial installation costs $\dim S_0$ writes.

For the lower bound, each unchanged coordinate must
lie in the intersection, and the unchanged coordinates
are independent. For simultaneous attainment, insert
$I_t=S_t\cap S_{t+1}$ between consecutive states, with
inclusion maps $S_t\leftarrow I_t\rightarrow S_{t+1}$.
Apply the classical
[interval decomposition](../../literature/papers/2010-carlsson-de-silva-zigzag-persistence.md).
If an interval contains $I_t$, it also contains both
neighboring states, by injectivity of both maps. The
corresponding basis vector represents the same ambient
row on the two states, since both maps are inclusions.
Choose one slot for that coordinate throughout its
interval. Retire ending slots before placing new
coordinates. The intervals crossing a cut transition
carry a basis of $I_t$, so only the newly beginning
coordinates need writes. The maximum simultaneous
interval count at the state boundaries is
$\max_t\dim S_t$, which suffices for slot allocation.
This is a write-count result for prescribed row spaces.
It neither chooses the row spaces nor bounds the
workspace needed during a transition.

**When a single port suffices.** Consider two $q$-word
vectors $x,y$ from the matrix path, with an early exact
reader of both and a later reader of $(x+y,z)$.
Operations are exact in the declared word domain, for
example addition and subtraction modulo the word
radix with the same interpretation at both readers.
A two-vector state is allowed. The early reader is
serviced from a locked old layout. After its snapshot,
there is a retirement window of $q$ write slots before
the later reader. The fresh vector $z$ is unavailable
before that window. Assume the old read ports, local
vector latches and vector unit can supply both operands
and finish the relevant add or subtract before the
window. These latches feed the arithmetic and early
reader but cannot serve as persistent state for the
later reader. The later reader can access the result
only via the state store.

With fixed raw slots $(x,y)$, neither final coordinate
has already been stored. For independent $x,y,z$, the
old and new row spaces intersect in the $x+y$ rows,
but no raw slot belongs to that intersection. The
window therefore needs $2q$ writes. With slots
$(x,x+y)$ established at production, inverse subtraction
recovers the early output and retirement writes only
$z$, in $q$ slots. A second write port can serve the raw
layout if it provides the missing $q$ writes, the bank
placement allows the concurrent writes, and the local
path supplies the corresponding data rate.

Both layouts perform $2q$ initial writes and service
two $q$-word vector reads for each reader. Under direct
producer forwarding, the encoded layout adds one
vector add at installation and one vector subtraction
at early release. The raw layout adds one vector add
at retirement. Forwarding or the two arithmetic
opportunities can be absent, for example when the
producer releases the operands in different windows
with no free latch or when the early reader requires
raw bypass latency. The reduced write count then
cannot by itself justify the one-port route. This is
a parametric schedule and a condition for choosing a
route, with no measured device throughput implied.

### A rounded receiver can require more bits than its output

Consider an ordered FP32 contraction with BF16
operands and a BF16 result. The encoder must retain
a fixed-size record of its partial sum before an
independent tail of BF16 operands becomes available.
It cannot replay the prefix or access any other
prefix-dependent side record. The decoder must
produce the same result for every admissible tail.
This is the numeric condition in a cut-retention
contract; the physical cost of the record depends on
where it is kept and how many such records coexist.

For one output lane, use three prefix coefficients
$1,2^8,2^{16}$. All coefficients and every signed byte
digit from $-255$ to $255$ are exactly representable
in BF16. Using all three digits with a common sign
reaches every integer $u$ from $-(2^{24}-1)$ to
$2^{24}-1$. The ordered FP32 prefix computes it
exactly. Permit an independently supplied tail with
the same coefficients and the same signed-digit
domain. For two distinct prefix values $u,v$, choose
the same tail representing $-u$. The first result is
exactly zero. For like signs, every intermediate in
the second calculation remains in the exact integer
range, and the final difference $v-u$ is nonzero.
For opposite signs the tail terms and $v$ have the
same sign, and rounding cannot yield zero. Zero cases
follow by direct addition. BF16 rounding preserves
the distinction between zero and a nonzero result
of magnitude at least one. The argument even
separates the two outputs under a uniform absolute
error budget strictly below one half.

Replicate the construction on 128 disjoint lane
inputs. There are $(2^{25}-1)^{128}$ jointly reachable
prefix states. Any two differ in at least one lane,
and choosing a tail that cancels one of the vectors
distinguishes them. Even a record with arbitrary
cross-lane coding needs
$\lceil128\log_2(2^{25}-1)\rceil=3{,}200$ bits.
The equality follows from
$(1-2^{-25})^{128}>1/2$. A 25-bit signed integer
for each lane attains this bound on the constructed
prefix family. The construction also has the
geometry of an interior C512, 3×3 convolution after
nearest-neighbor doubling by two. At an even-even
output position the first and last spatial taps read
distinct low-resolution pixels. Assign three disjoint
channels per lane at the first pixel for the prefix
and the same channels at the last pixel for the
tail, with all other terms zero. Use tap-major
ascending K and cut after the first tap. This is a
family of legal coefficients and inputs, not a
claim about captured SDXL weight values or about
joint encoding across different spatial rows.

The lower bound addresses distinguishability, not the
number of bits in a BF16 output. A positive width
certificate requires a narrower domain for the
partial. For example, if it is guaranteed to take
values on a known dyadic lattice in a known bounded
interval, store the exact integer lattice index in
the number of bits needed to name those values.
Restore the original FP32 partial before the next
operation. This preserves even a nonlinear
downstream consumer if the rest of the operation
order is unchanged. Any dynamic lattice metadata,
restore time or inspection cost belongs to the
service budget.

### Certifying a narrow partial from operand bounds

Suppose weights and activations at a scheduled cut
already have exact integer coordinates in known
dyadic units. Let the integer weight at output lane
$j$ and position $i$ be $w_{ji}$. Assume the prefix
arithmetic is exact on this domain in a common
lattice unit for that lane. For example, a bound of
$2^{24}$ on the sum of absolute integer product
magnitudes ensures exact FP32 accumulation when
scaling stays within normal range or at zero.
This condition is on the actual prefix order,
independently of later output rounding.

Group source coordinates by a bound that is available
before committing the record. For group $g$, let
all its integer coordinates lie in $[l_g,u_g]$.
For each prefix and output lane, prepare
$P_{jg}=\sum_{i\in g}\max(w_{ji},0)$ and
$N_{jg}=\sum_{i\in g}\min(w_{ji},0)$.
The partial lies between
$$
L_j=\sum_g(l_g P_{jg}+u_g N_{jg}),\qquad
U_j=\sum_g(u_g P_{jg}+l_g N_{jg}).
$$
The endpoints are attained on the independent box:
choose each coordinate at the sign-dependent endpoint.
If multiple positions read the same source coordinate,
first sum their weights for this endpoint calculation.
That preserves the exact prefix value and may shrink
the interval. Certify the underlying FP32 order with
the absolute bound on the uncombined operations.
If known affine residue classes also apply, use a
common divisor of their coefficient-weighted strides
when indexing lattice points between the endpoints.

Encode the integer offset from $L_j$ with
$\lceil\log_2(U_j-L_j+1)\rceil$ bits in the unit-stride
case. The decoder reconstructs $L_j$ from the same
header and weight summaries and restores the exact
FP32 value before continuing in the original order.
The record can be narrow even when its location
in the numeric range changes by a large amount.
The header is part of the record. Reconstruction
work, signed-zero constraints and any simultaneous
uncompressed copy must be charged.

For a concrete sufficient domain, take a K axis of
length at most 4,608, integer weights of magnitude
at most seven and unsigned activation coordinates
at most 255. Let the BF16 inputs and weights
already represent these dyadic coordinates exactly.
The absolute product sum is at most 8,225,280
integer units, within the FP32 exact-integer bound.
If the activation range in a source patch is at
most 64 integer units, the width of every prefix
interval is at most $64\cdot4{,}608\cdot7=2{,}064{,}384$.
Thus every lane fits in 21 bits. A single patch
range descriptor plus precomputed signed summaries
suffices to certify any prefix on this domain.
This is a restricted exact operand family. It does
not convert arbitrary BF16 activations or weights to
bounded integers with a guarantee of no error.

Timing determines whether this certificate is usable.
If the input path supplies a verified range before
the first irreversible storage commitment, the
dispatcher may reserve a narrow slot on success and a
wide one otherwise. A statistic established only
after that commitment cannot certify past capacity.
A wide fallback that may be needed after a narrow
admission must have a reserved destination, a
recomputation path, or a separately proved admission
rule. Statistics gathered from only part of the
patch cannot establish its full range without an
independent bound on the unseen positions.

## One combined architecture test on a mixed graph

The width of a retained value, the last useful time
to learn a route, and the bandwidth to acquire that
knowledge are separate design quantities. A single
instance can make all three binding.

Use $n$ independent N128 matrix prefixes on the
[finite BF16 operand family](#a-rounded-receiver-can-require-more-bits-than-its-output).
After the cut, add the separately supplied matrix
tail, round to BF16, and apply a ReLU on each
lane. The same 400 B lower bound holds for every
prefix. Given distinct prefixes, choose the one
with the smaller value in a differing lane and
cancel that entire vector in the tail. It gives
zero after ReLU while the other prefix gives a
positive value in that lane. These prefixes have
independent tail choices. Thus a concatenated
record of $b$ retained options needs
$\lceil128b\log_2(2^{25}-1)\rceil=3{,}200b$ bits
for the illustrated values $b\le6$, even with a
joint encoding across those prefixes. Packing the
per-lane integer code attains the bound. The
argument uses exact final output and therefore
enforces the accuracy needed by both routes.

The controller reserves the resident and reload
paths under the
[two-route service model](SERVICE.md#trading-an-early-route-hint-for-retained-options).
Each path unit already includes the service to
retrieve the appropriate record and to deliver the
same tail operand before its consumer deadline.
An unassigned option holds its exact data in
staging, with no reread or other prefix-dependent
record available until a route is committed.
Allocation and probe choices depend on control
flags, not on the numerical payload; if a design
uses their indices or path allocations to encode
the payload, those choices are additional stored
information and must enter the budget. The buffer
and two paths are reserved on separate resources
in this construction. If they share ports or
physical slots, their reservations must be
recomputed before applying the test.

For six inputs, fix four flag probe slots before
commitment, then require an early decision before
the remaining flags arrive. Let the residual route
capacities be $(6-k,k)$ for the flag sum $k$.
With a staging cap of 1,200 B, at most three options
can stay unassigned. The
[probe and hint bound](SERVICE.md#a-short-route-hint-can-require-more-input-observations)
then requires at least three distinct hint values.
One bit is infeasible, and two bits suffice.
A one-bit interface can instead use either a fifth
probe slot or a fourth 400 B staging record. It
can also use a verified producer aggregate that
arrives before commitment and is not constrained
to those individual probes. Each of these changes
repairs the same exact graph and timing contract,
given the stated resource reservations. Ignoring
the ReLU receiver could give the wrong state
width, and assuming the count is observed directly
would give the wrong observation interface.
A single fixed assignment, even one selected
offline to minimize the worst case, cannot cover
both extreme residual allocations.

This is an exact joint separation for a declared
graph and route class. It supports a conditional
architecture prediction: adding a hint port is
useful only if the producer can change the
available observation class before commitment.
Otherwise the design needs a new service window
or a physically available retained option. The
separation does not exclude other graph rewrites,
more informative built-in observations or a new
backing store capable of reconstructing the tail
operand from existing data.

## Marginal profiles do not determine the device choice

A [scenario-aware dataflow model](../../literature/papers/2011-stuijk-scenario-aware-dataflow.md)
can represent separate execution scenarios, buffers,
and transitions, provided their behavior is supplied.
Likewise, linear realization and max-plus timing give
strong guarantees on specified observations and
calendars. The missing input for a device choice can
be the joint relation between the value to preserve,
the encoder's observations and the physical scenario.
Even complete pairwise profiles need not determine that
relation.

**An exact separation.** Work in the binary vector
space $G=\mathbb F_2^B$. Let $X$ be the numerical
value at a graph cut, $A$ a read-only observation
known to both encoder and later decoder, and $S$ a
scenario disclosed after a binding route choice.
The allowed input triples obey
$$
X+A+S\in D
$$
for a fixed linear subspace $D\subseteq G$.
The encoder and route controller see $(X,A)$ before
commitment. A producer holding $S$ can send a bounded
early hint. The only legal route at commitment is
the label $\Pi S$ for a fixed linear projection
$\Pi$. For example, the selected bank or transfer
window is the only one with a reservation in that
scenario. Once the scenario is disclosed, the
reader must recover $X$ exactly. The route label,
and the hint computed only from $S$, are functions
of the already disclosed scenario at this point.
Any other prefix-dependent allocation observable
at the reader must be counted as part of the retained
record.

Exactly $\dim D$ retained bits suffice and are
necessary. For each fixed $(A,S)$ the allowed $X$
form one coset of $D$, whose members need distinct
records. A linear map injective on $D$ gives a
record of that width and allows reconstruction from
the known coset. Independently, the minimum number
of early hint bits is $\dim\Pi(D)$. For fixed
$(X,A)$ the possible route labels form a coset of
$\Pi(D)$, so they require distinct early hint values.
Let the producer send a linear map of $\Pi S$
that is injective on $\Pi(D)$. The controller can
then recover the label from its known coset.
Both encoders can be used together. The minimum
is conditional on the producer holding $S$ and
the controller receiving the hint in time. When
that port can convey fewer bits by the commitment
and no choice can be staged, the required route
is impossible regardless of the retained bit
budget. These exact widths measure information,
not the time to compute or transmit the maps.

For any $D$, each pair $(X,A)$, $(X,S)$ or $(A,S)$
has full support $G^2$. If $A,S$ are independent
uniform vectors and the offset in $D$ is uniform,
each pair even has the same uniform distribution
for every $D$. Nevertheless with $B=2d$ and
$\Pi$ the projection onto the first $d$ coordinates,
take $D$ to be either the first or the last $d$
coordinate axes. Both need $d$ retained bits.
The first needs $d$ timely hint bits and the second
needs none. The oracle route budgets and the
pairwise profiles agree in both cases. To vary
retention as well, take $D=\{0\}$ or $D=G$.

The conclusion applies to mixed-graph cuts even if
the finite exact numeric values are represented as
BF16 lane values zero and one and the final
observable vector passes through ReLU. The binary
linear relation is on admitted values and observations,
not a presumption that the tensor graph computes
binary linear maps. The construction is an exact
counterexample to a comparison based on marginal
profiles. It is not a claim that scenario-aware
dataflow cannot express the joint relation after
an appropriate expansion. The candidate contribution
is to derive the required relation, observation
width and timing directly from structured numerical
and physical contracts before selecting an execution
scenario or a hardware capability.

## Reusing an early linear hint at a late reader

A common affine ancestor can supply the joint support
without enumerating histories. Let $Z$ be arbitrary in
a finite-field vector space, after parametrizing any
fixed affine support and subtracting known constants.
Write $P,Q,E,L,H$ for subspaces of linear observations
of $Z$. Early side information is $P$, and the early
action requires the values of $E$. Late side information
is $Q$, and the exact late reader requires $L$.
A producer able to evaluate $H$ may transmit a linear
hint whose row space is $S\subseteq H$. Require it to
arrive at the early action and remain readable through
the late deadline. A separate checkpoint encoder sees
the values required at $L$ and can store independent
linear combinations. The scratch and hint use two
declared budgets; if charged to one physical arena,
their simultaneous payload belongs in that arena.

Assume $E\subseteq P+H$, since otherwise the early
decision is impossible even with the whole producer
message. Form two pairs of subspaces in $H$:
$$
A_0=H\cap P,\quad A_1=H\cap(P+E),\qquad
B_0=H\cap Q,\quad B_1=H\cap(Q+L).
$$
The minimum number of early hint symbols for the
action alone is $e=\dim A_1-\dim A_0$. An
early-valid hint must project onto $A_1/A_0$
within $S\cap A_1$. The baseline checkpoint size
is $\dim(Q+L)-\dim Q$. A hint $S$ can remove
exactly
$$
g(S)=\dim(S\cap B_1)-\dim(S\cap B_0)
$$
of those checkpoint symbols. This follows by the
rank increment from adding $L$ to $Q+S$. Different
remaining output values in any one fiber require
different checkpoint records, even with a
nonlinear checkpoint encoder.

The exact most reuse among minimum-size early hints is
$$
c=\min\bigl\{
 \dim(A_1\cap B_1)-\dim(A_0\cap B_1),
 \ \dim(A_1\cap B_1)-\dim(A_1\cap B_0)
\bigr\}.
$$
For any required reduction
$0\le u\le\dim B_1-\dim B_0$, the minimum linear
hint size satisfying both readers is
$$
h_*(u)=e+\max(0,u-c).
$$
Thus the reuse of the minimum early hint depends
on common complements, beyond counting identical
rows in the two demands.

**Proof.** From any valid hint take a subspace
$T\subseteq S\cap A_1$ that complements $A_0$ in
$A_1$, with $\dim T=e$. The intersection $T\cap B_1$
avoids $A_0\cap B_1$, and its useful portion
projects into $(A_1\cap B_1)/(A_1\cap B_0)$,
so its gain is at most $c$. To attain $c$, in
$A_1\cap B_1$ find a $c$-dimensional subspace
disjoint from both $A_0\cap B_1$ and $A_1\cap B_0$.
This is possible over any field: enlarge the smaller
of the two subspaces to equal dimension, pair bases
of their complements to their intersection, take
the spans of the paired sums, and add a complement
of their sum in the ambient space. The resulting
common complement avoids both and has the smaller
codimension. Extend it to $T$ complementing $A_0$
in $A_1$. It contributes $c$ independent directions
modulo $B_0$, attaining the maximum. Each additional
hint dimension can raise $g$ by at most one. Choose
additional rows of $B_1$ with independent images
modulo $B_0$ and the already useful hint rows to
increase that gain by one at each step. This proves
both the lower bound and the construction.

For example, the early controller knows $x$ and
needs route label $y$. The later reader knows $y$
and requires $x$. The hint producer sees both.
An early raw hint containing $y$ leaves a
checkpoint requirement for $x$. Sending $x+y$
uses the same one-symbol hint and lets both
readers recover their values. If the hint is
forwarded rather than stored through the later
deadline, that route has to be paid for explicitly.
The example distinguishes reusing a physically
observable message from relying on a separate
scenario label that is revealed only later.

This comparison allows arbitrary relative ordering
of $P$ and $Q$, unlike the earlier nested-observation
theorem. The construction is exact for linear hints
and the stated affine support. At a nonlinear tensor
operation one needs either a proved affine regime
valid on the admitted inputs or an analysis of the
actual reachable support. Dropping that requirement
and fitting a linear link from sampled activations
does not certify either part of the interface.

## One exact hint before a nonlinear mask is known

Let a mixed tensor graph expose two independent
$B$-lane vectors $X,Y$ of bits, with $B\ge1$.
Before the early decision the producer sees $X,Y$
and issues one message. The controller knows $X$
and must recover $Y$, for example as a routing
descriptor. At the late reader the original $X$
is no longer present, $G$ is disclosed, and the
reader sees $Q=Y\oplus(G\odot X)$ and must recover
$X$. Here $G$ can be any independent binary mask,
$\oplus$ is bitwise addition modulo two, and
$\odot$ is lane-wise multiplication. Neither
early endpoint knows $G$ before sending the
message. The same message serves both readers,
with no other prefix-dependent state.

This is a finite mixed operator graph, not an
assumption that arbitrary tensor arithmetic is
linear over bits. A matrix stage can propagate
the binary operands in BF16. For bits, the
masked vector operation can be implemented with
$\operatorname{ReLU}(G+X-1)$ for the product,
and $a+b-2\operatorname{ReLU}(a+b-1)$ for
the exclusive-or of two bits. These additions,
signed unit offsets and multiplications by two
are exact in the declared finite arithmetic.
Each fixed mask gives an affine support over
the binary field, but the mask is a late
nonlinear branch parameter.

**Known mask.** A $B$-bit hint
$Y\oplus((\mathbf 1\oplus G)\odot X)$
works for both readers. The early controller
cancels the known expression in $X$; the later
reader XORs the hint with $Q$ to obtain $X$.
At least $B$ bits are necessary because the
early controller must recover all $2^B$
possible values of $Y$ for fixed $X$.

**Unknown mask.** Exactly $B+1$ bits are
necessary and sufficient, even allowing a
nonlinear encoder. For each fixed message,
the early decoder allows at most one $Y$ for
each $X$. A message cannot occur at two
complementary values $X$ and $\overline X$:
if the associated values are $Y,Y'$, choose
$G=Y\oplus Y'$. The two histories then have
the same $Q$ and mask, while their required
late values differ. At most $2^{B-1}$ of the
$2^{2B}$ pairs can share any one message,
forcing at least $2^{B+1}$ messages.

For attainment let $R$ be the cyclic shift
$(RX)_i=X_{i+1}$, with wrap at $B$. Send
$(U,X_1)$, where $U=Y\oplus RX$. The early
controller can recover $Y$ directly. At the
late reader set $V=Q\oplus U$ and use
$$
X_{i+1}=V_i\oplus G_i X_i.
$$
Starting from the transmitted $X_1$ determines
all coordinates; the wrap equation holds on
every admitted input. Thus lack of an early
mask costs one bit across the whole vector,
not one bit per lane or a retained copy of
$X$. The mask itself remains a separately
required late observation.

**Physical alternatives.** Segmenting the rotation
into groups of at most $\ell$ lanes and sending
one anchor per segment gives $B+\lceil B/\ell\rceil$
bits and at most $\ell-1$ dependent recurrence steps
per segment. Within a segment, these recurrences
are affine maps of one bit. Their associative
composition allows a parallel prefix circuit if
its ports, fan-in and depth can be afforded. The
individual recurrence is exact, whether serial or
parallel. A bit-optimal message is not necessarily
the schedule-optimal one.

For $B=128$ the cyclic record uses 129 bits and
eight segments of 16 lanes use 136 bits, or 17
packed bytes. Both that record and two separate
raw 128-bit fields fit in one 32 B transfer if
each record occupies its own aligned slot. Hence
this exact coding difference cannot by itself
reduce the number of transfers on such an
interface. Packing multiple adjacent records or
using bit-addressed state could change the physical
result, but then the concurrent lifetimes and
the decode schedule must also be compared.

### One low digit anchors a prime-power word code

Extend the preceding problem to words in
$R=\mathbb Z/p^k\mathbb Z$ for prime $p$. Set
$M=p^k$, let $X,Y\in R^B$ be arbitrary, and
allow every $G\in R^B$ at the late reader.
That reader sees $G$ and $Q_i=Y_i+G_iX_i$ in
$R$ and needs $X$. The early reader sees $X$
and needs $Y$. The one message is generated
from $X,Y$ without $G$. No further
prefix-dependent state is available. If $G$
is known in advance, $M^B$ messages suffice:
send $Y+(G-1)\odot X$ and subtract it from
$Q$ at the late reader. The early reader's
$M^B$ possible values of $Y$ for fixed $X$
give the matching lower bound.

With unknown $G$, the exact minimum is
$pM^B$ messages, including for nonlinear
encoders. To see the lower bound, fix a
message. Each $X$ can have at most one $Y$
in that message class. If two $X$ vectors
differ by a unit of $R$ in every coordinate,
one can choose $G$ so their late observations
$Q$ coincide despite any associated $Y,Y'$.
Such $X$ vectors therefore cannot share a
message. Reduce the $X$ vectors modulo $p$
and partition the residue vectors into
cosets of the all-ones line. Any two
different residues in one coset have unit
differences in all coordinates, so a message
can include lifts of at most one residue per
coset. There are $p^{B-1}$ cosets and at most
$(M/p)^B$ lifts per residue. A message covers
at most $M^B/p$ of the $M^{2B}$ pairs
$(X,Y)$, proving the bound.

For attainment take canonical representatives
$X_i$ in $0,\ldots,M-1$, set $a=X_1\bmod p$,
and send $a$ and the $B$ words
$$
U_i=Y_i+X_{i+1}\quad(1\le i<B),\qquad
U_B=Y_B+\lfloor X_1/p\rfloor.
$$
The early reader can undo each addition. At the
late reader, put $V=U-Q$ and use
$X_{i+1}=V_i+G_iX_i$ for $i<B$. These recurrences
give $X_B=A X_1+C$ for known $A,C$ in $R$.
Set $X_1=a+pt$, with $t=\lfloor X_1/p\rfloor$.
The wrap equation is
$$
(1-pG_B A)t=V_B+G_B(Aa+C)\pmod M.
$$
Its coefficient is a unit. In fact for
$w=pG_B A$ its inverse is
$1+w+\cdots+w^{k-1}$ because $w^k=0$ in $R$.
Thus it recovers the unique actual $t$, and then
the full vector. The construction uses exactly
one additional base-$p$ digit over the known
regime. When $M=2^k$, only one extra bit is
needed for the entire vector of $k$-bit words.

This scope includes a composed exact integer
reader which presents the low $k$ bits of
$Y_i+G_iX_i$. If a wider exact integer
observation is already present, the code still
works by using its residue, but the minimality
argument concerns the residue-only observation.
If an earlier saturation or rounding changes that
residue, a new value-equivalence proof is needed.
The reversible code does not change the required
matrix accumulation arithmetic or its output
format.

**Aligned record budgets.** For 128 INT4 lanes,
the common record occupies 513 bits, or 65 packed
bytes, versus 128 B for two full vectors. On an
aligned 32 B interface that is three transactions
rather than four, if the message replaces both
transfers and stays accessible to both readers.
Eight 16-lane segments occupy 520 bits, also
65 packed bytes. These segments permit independent
decode jobs without increasing the aligned size.
For INT8 the corresponding figures are 129 packed
bytes (five transactions) versus 256 B (eight).
In either case sending the hint costs one more
aligned transaction at the early interface than
sending only $Y$; the total saving requires
removing the separate late $X$ transfer. The
decoder also needs the modular affine prefix
and the indicated unit computation and must
deliver $X$ by the actual late deadline.

### Exact residue cost after a monotone narrow read

Let a wide integer $z$ range over the bounded
lattice $\{a+gi: i_0\le i\le i_1\}$ with
positive integer step $g$. The late interface
reveals only the nondecreasing quantized value
$f(z)$, and the next operation needs $z\bmod M$.
For each reachable output $y$, let $n_y$ count
the lattice points with $f(z)=y$. The minimum
size of a separate residue supplement alphabet
is
$$
\max_y\min\!\left(n_y,\frac{M}{\gcd(M,g)}\right).
$$
Each fiber consists of consecutive lattice
indices. Their residues visit a cycle of length
$M/\gcd(M,g)$ without a repetition before the
cycle repeats. The decoder must distinguish every
distinct residue in a fiber. To attain the bound,
send the index from the start of the fiber modulo
that cycle length. The receiver can calculate the
first index from the declared domain and $y$.
This covers both clipped and interior bins.
The alphabet is sized for the largest fiber,
and the bookkeeping to identify its start still
has to fit the service calendar.

For integer round-to-nearest-even after division
by four, an interior even output can have five
consecutive integer preimages, and an odd
interior output has three. In particular
$-2,-1,0,1,2$ all round to zero. A general INT4
residue joint therefore needs three supplement
bits per lane if this bin is reachable in full.
One cannot charge only two bits for the
two-position shift: both tie endpoints belong
to the even bin. If the wide input instead lies
on the aligned lattice of multiples of four and
saturation is excluded, the rounded value itself
restores the residue by multiplication by four.
An unaligned lattice or a clipped bin needs its
own fiber check.

There is also a lower bound with the actual
[shared word hint](#one-low-digit-anchors-a-prime-power-word-code)
available. In the INT4 case, choose $G=0$, anchor
$a=0$ and hold $U$ fixed with last word $U_B=2$.
Allow every $Y_i$ to range independently over the
signed values $-2,-1,0,1,2$. Set the remaining
$X_{i+1}=U_i-Y_i\pmod {16}$, and choose
$X_1=2(2-Y_B)$ in canonical representatives.
All resulting histories satisfy the fixed hint,
and $Q=Y$ has rounded output zero in every lane.
Every distinct $Y$ gives a distinct $X$. Hence
any supplement to this particular common hint
must distinguish $5^B$ states even if its encoder
and decoder can use the whole hint. At $B=128$
it needs at least 298 bits. Different common
hints or a different observed arithmetic
contract require their own lower bound.

## A code-independent limit for a rounded late observer

Let $X$ and $Z$ be independently variable finite
values. The early reader knows $X$ and must
recover $Z$. The late reader knows $f(Z)$ and
needs only $g(X)$ for specified deterministic
functions $f,g$. One common message must meet
both requirements with no other data-dependent
record. Write $M=|\mathcal Z|$, $K=|g(\mathcal X)|$
and $J=\max_y|f^{-1}(y)|$. The minimum common
message alphabet is exactly
$$
H=\max(M,KJ).
$$
A known affine join $Z=Y+G\odot X$ on fixed-width
word codes is such a case when the coefficient
$G$ is available early. Given $X,G$, recovering $Z$
is equivalent to recovering $Y$. If $Y$ ranges
over all words independently of $X$, then so
does $Z$. Fixing one allowed coefficient value
gives the same lower bound for codes that must
work before that coefficient is known, but may
not give a sufficient code in the unknown case.

For the lower bound, a fixed $X$ needs $M$ distinct
messages. For a largest fiber of $f$, choose a
representative of each $g$ class of $X$. All $KJ$
pairs must have different messages. A collision
between two distinct $g$ classes would fail the
late reader. A collision within a class but with
different $Z$ would fail the early reader for its
fixed representative.

For an optimal code, enumerate the $Z$ values
as integers $0,\ldots,M-1$, placing each fiber of
$f$ in a consecutive block, and number the late
classes $u=g(X)$ from zero to $K-1$. Send
$(\operatorname{index}(Z)+uJ)\bmod H$.
For fixed $X$ the translation is invertible on
all indices, since $H\ge M$. For a fixed fiber of
$f$, the class-dependent translations place that
consecutive block in disjoint positions modulo
$H$, since its length is at most $J$ and
$H\ge KJ$. This lets the late reader identify
its required class. The result is a constructive
form of two-receiver compatible labeling, without
a priority claim for the underlying coloring
problem. Independent identical lanes give the
exact alphabet $H^B$ on a $B$-lane vector by applying
the same argument to the Cartesian products.

**INT4 geometry at a nearest-even boundary.**
Let $Z$ be a signed INT4 value and let $f$ divide
it by four and round to nearest even without
saturation within this small domain. The largest
fiber has size five. If the late reader needs all
of $X$ exactly, then $M=K=16$. The exact common
alphabet is 80 per lane for known $G$, and the
same value is a lower bound for any common code
when unknown $G$ includes a fixed admissible
value. For 128 lanes this is at least 810 bits
and therefore four 32 B transfers. This physical
obstruction no longer depends on the particular
[residue hint](#one-low-digit-anchors-a-prime-power-word-code).

If instead the only late obligation is the exact
ReLU of signed INT4 $X$, then its eight distinct
outputs give $K=8$ and $H=40$. With known $G$, a
simple six-bit label per lane achieves three
32 B transfers for 128 lanes. Packing four
base-40 labels in 22 bits gives 88 payload
bytes, leaving eight bytes under that aligned
budget if those grouping operations can be
served. In this example the exact ReLU is the
declared output. If any later reader also
requires the signed preactivation, $K$ returns
to 16 and the saving disappears. The earlier
raw $Y$ occupies two transfers, so the common
three-transfer message still consumes an extra
early slot in return for avoiding the separate
late record. The link order and arithmetic to
form and decode the labels must fit both
reader deadlines.

## The joint late alphabet of a ReLU and a linear branch

Let $X\in\{-a,\ldots,0,1,\ldots,t\}^B$ range over
all values in an exact integer domain. Suppose the
complete late output obligation is
$(\operatorname{ReLU}(X),WX)$, with the linear
branch evaluated exactly. Let $S$ be the zero
coordinates of the ReLU output. For fixed ReLU
values, the coordinates outside $S$ are known
and the coordinates in $S$ can independently
range through $-a,\ldots,0$. The exact joint
alphabet is therefore
$$
K=\sum_{S\subseteq\{1,\ldots,B\}}
 t^{B-|S|}
 \left|\{W_S x:x\in\{-a,\ldots,0\}^{|S|}\}\right|.
$$
This counts different required output tuples,
not their preimages. For a late observer already
guaranteed to know part of the tuple, the
relevant conditional counts can be smaller.
If another consumer needs the unreduced
preactivation, count that output as well.

For one unweighted sum over a group of $n$
coordinates, the variable part is a consecutive
integer interval of $a|S|+1$ sums. The binomial
formula gives
$$
K_n=(t+1)^n\left(1+\frac{an}{t+1}\right).
$$
Disjoint groups multiply their alphabets.
For signed INT4, $(a,t)=(8,7)$, so an
$n$-lane group gives $8^n(n+1)$ exact joint
values. One exact sum of 128 lanes adds only
$\log_2(129)$ bits to the logarithm of the
ReLU-only alphabet. An independent raw identity
reader instead restores the full $16^{128}$
possibilities. Thus the existence of a second
linear reader alone does not determine the
checkpoint width.

Even identical matrix dimensions and rank can
give different widths. Compare groups of four
lanes with unit weights to a projection with
weights $(1,16,256,4096)$. Given the ReLU output,
subtract the contribution of the known positive
lanes. On the other lanes, the absolute
nonpositive values are base-16 digits from
zero through eight. The weighted value identifies
every such digit, so the pair of branch outputs
uniquely identifies the original four INT4
values. Both projections have rank one and
the same number of inputs and outputs. The
weights are exactly representable in BF16 and
the ordered sum of products is exact in FP32
over the declared domain. In the positional
case the largest possible absolute sum is
$8(1+16+256+4096)<2^{24}$. Do not apply the
injectivity result if a downstream narrowing
changes that exact weighted output.

**Aligned common-code example.** Keep the
[known-coefficient contract](#a-code-independent-limit-for-a-rounded-late-observer)
with early INT4 recovery and a late
round-to-nearest-even value after division by
four. Every independent four-lane group has
$M=16^4$ and $J=5^4$. With the unweighted
sum along the ReLU branch, $K=8^4\cdot5$.
The common alphabet therefore has size
$KJ=12{,}800{,}000$ and fits in 24 bits per
group. Groupwise coding of 128 lanes occupies
96 B, exactly three 32 B transactions. With
the positional weights $K=16^4$ instead. For
all 128 lanes the exact alphabet now forces
four transactions even with a joint code
across groups. The same scalar output count
and the same number of matrix products
therefore yield different interface choices
at the same exactness.

A group encoder can index a ReLU vector
followed by the offset of its aggregate within
the interval for its zero mask. For uniform
weights, a prefix with $z$ fixed zero lanes
and $m$ remaining positions has
$(t+1)^m(az+1)+am(t+1)^{m-1}$ completions
including the sum label, with the second
term zero at $m=0$. These counts implement
the index and its inverse with bounded
per-group arithmetic and no full-support
table. They must be priced before claiming
a scheduled win. No unrestricted downstream
model can be assumed to have either of
these exact obligations without checking
all its consumers.

### A weight-only count for bounded divisibility chains

For the
[ReLU and scalar projection](#the-joint-late-alphabet-of-a-relu-and-a-linear-branch),
suppose all nonzero weight magnitudes lie in a
finite divisibility chain
$v_1<\cdots<v_m$, so each divides the next, and
$v_m/v_1\le a+1$. Zero weights simply carry
their ordinary ReLU classes. Work in a domain
where the projection is evaluated exactly and
its full result is required.

For every nonempty set $S$ of nonzero weights
on zero ReLU coordinates, let $d$ be the
smallest magnitude appearing in $S$. After
fixing positive coordinates, shift negative
coefficient digits to replace them by
nonnegative digits and a known offset. Divide
the resulting weights by $d$. They start with
one and are all integers at most $a+1$. The
first digit spans $0,\ldots,a$. If the current
sum spans an integer interval of length $L+1$,
adding a digit with weight $w\le L+1$ extends
it to a complete interval of length $L+aw+1$.
This follows by taking the union of its
integer translates by $0,w,\ldots,aw$.
Induction applies here from the first digit.
Thus the exact size of the image for that mask
is $1+a\sum_{i\in S}|w_i|/d$. The first value
of the lattice can depend on signs and known
positive activations, but its cardinality does
not.

Group all magnitudes $v_j$ with multiplicities
$m_j$. Set $h=t+1$ and $\rho=t/h$ and let $n$
count all lanes, including zero weights.
To compute the joint alphabet, give each lane
one zero ReLU choice and $t$ positive choices.
Normalize the count by $h^n$. The apparent
probability of a zero is then $1/h$ solely as
a counting device, without any distribution
assumption about the actual activations. The
contribution of each possible smallest active
magnitude yields
$$
K=h^n\left[
1+a\sum_{j=1}^m
\rho^{\sum_{l<j}m_l}
\left(
 \frac{m_j}{h}+
 (1-\rho^{m_j})
 \frac{\sum_{l>j}m_lv_l}{h v_j}
\right)
\right].
$$
The first inner term sums the expected count of
selected positions in the minimum group, after
excluding all smaller groups. If this count
is zero the term is zero automatically. The
second inner term counts the contributions
from higher magnitudes when at least one
minimum-group position is selected. Zero
weights affect neither term. Sorting, prefix
counts and suffix weight sums give this
exact count with one pass after grouping,
without enumerating input values or masks.
For a family of projections on disjoint
groups, multiply their joint alphabets.

**A boundary without full recovery.** For signed
INT4, four-lane groups with absolute magnitudes
$(1,1,2,4)$ give $K=24{,}712$ late classes.
Changing only the weights to $(1,2,4,8)$
gives $K=28{,}296$. Both sets satisfy the
divisibility criterion, and neither distinguishes
all $16^4$ inputs. Both sets are exact in the
BF16-operand and FP32-accumulator domain
used for the grouped comparison. With the
same rounded observation ($J=5^4$ per group)
and known coefficient in the shared code,
the required alphabets per group are
15,445,000 and 17,685,000, respectively.
The first fits in 24 bits. The second exceeds
$2^{24}$. Across 32 independent groups even
arbitrary joint coding needs more than
768 bits for the second family. The aligned
choice changes from a feasible three-transaction
record to a minimum of four. It changes
before the projection becomes injective.

This certificate is an offline arithmetic count
for a specific structural family. It can select
a representation width without collecting
activations, provided the admitted inputs and
exact reader are justified. It does not certify
that a particular encoder, grouping operation
or parallel reader can meet the early drive
and late decode budgets. For matrices with
overlapping rows the joint image is not the
product of the scalar images.

## Overlapping pair readers and cycle consistency

Consider independent integer lane values
$X_i\in\{-a_i,\ldots,t_i\}$ with $a_i,t_i\ge0$.
The complete exact late output consists of their
ReLU values and a graph of pair reads. Edge
$uv$ returns $X_u-\sigma_{uv}X_v$ with a fixed
sign $\sigma_{uv}\in\{-1,1\}$. This includes both
sums and differences; compute the sums without
rounding or clipping. Call a component consistent
if signs $s_u\in\{-1,1\}$ can be assigned so that
$s_u=\sigma_{uv}s_v$ on all its edges. A traversal
establishes this precisely when every cycle has
sign product $+1$. An isolated coordinate is
consistent.

For a component $C$, the number of jointly
distinguishable late values is exactly
$$
K_C=
\begin{cases}
\displaystyle\prod_{i\in C}(a_i+t_i+1)
             -\prod_{i\in C} a_i,
 & \text{if } C \text{ is consistent},\\
\displaystyle\prod_{i\in C}(a_i+t_i+1),
 & \text{otherwise}.
\end{cases}
$$
Independent components multiply these counts.
One can compute them by signed connectivity and
products, without enumerating input vectors or
ReLU masks.

For two inputs with identical pair reads, their
difference satisfies the edge sign equations.
In an inconsistent component a cycle forces the
difference to equal its negative, hence it is
zero over the integers. In a consistent component
the only degree of freedom is the common offset
after multiplying by the fixed vertex signs.
If any ReLU output is positive, the corresponding
original lane value is known, so the offset is
fixed and the whole component is determined.
The only remaining possible collisions occur with
all ReLU outputs zero. On that restricted box
multiply each coordinate by its vertex sign
and shift its lower endpoint to zero. This
gives independent interval coordinates
$z_i\in[0,a_i]$. Each equivalence class consists
of common translates inside the box. Subtract
the minimum coordinate to obtain its unique
representative with at least one zero. Counting
those representatives gives
$\prod_i(a_i+1)-\prod_i a_i$ for the all-zero
ReLU output. Restoring the input vectors with
at least one positive coordinate gives $K_C$.
This also gives a canonical exact record: use
the original coordinate vector if a positive
lane exists, and the shifted representative
otherwise. The reader need only reconstruct
the two specified outputs, for which the
representative is sufficient.

For pair sums alone, consistency is ordinary
bipartiteness. Adding a reader inside a
consistent component changes nothing if its
sign agrees with the existing sign assignment.
An edge with the other sign removes the
remaining translation freedom. An edge
joining two components can reduce freedom
even without a cycle: the two independent
offsets become one. Thus tensor shape and
the number of readers are insufficient to
count the exact state. The conclusion also
differs from a **modular** pair-read model,
where a contradictory cycle need not force a
zero difference, because $2d=0$ can have
nonzero solutions.

**Aligned threshold for the common INT4 record.**
At signed INT4, a component with $n$ coordinates
has $K_C=16^n-8^n$ if consistent and $16^n$
otherwise. Connect this receiver to the
[known-coefficient common-code example](#a-code-independent-limit-for-a-rounded-late-observer),
where the other reader has five preimages
per lane in the largest rounding bin.
The total exact common alphabet is
$\max(16^{128},5^{128}\prod_C K_C)$.
A consistent pair gives 192 late classes
rather than the 256 raw pairs, and an isolated
lane gives eight. A perfect matching of all
128 lanes still requires four 32 B transfers:
$5^{128}192^{64}>2^{768}$. If $m$ lanes are
isolated and the rest form disjoint signed
pairs, the needed savings from distinct late
classes are at least
$128\log_2(80)-768$. The available savings
are
$$
m+\frac{128-m}{2}\log_2(4/3).
$$
The smallest admissible even $m$ is 20.
Consequently the model does admit a
three-transfer record for that family,
while linking just one further pair of
isolated lanes makes four transfers necessary.
This comparison holds at the same exact graph
output and asks which graph topology can use a
given interface. It does not propose removing
a required pair read from a fixed graph.

## Exact state when a late reader uses LayerNorm

Use the mean and variance of the declared group as in
[Layer Normalization](../../literature/papers/2016-ba-layer-normalization.md).
Let $z=X-\operatorname{mean}(X)\mathbf 1$ on a
group of $B$ lanes. In exact arithmetic this reader
returns $z/\sqrt{\|z\|_2^2/B+\epsilon}$ before
elementwise affine parameters. Take fixed
$\epsilon>0$ and nonzero gains on all lanes.
The norm of the pre-affine result is a strictly
increasing function of $\|z\|_2$. Therefore equal
outputs have equal centered norms, equal scale
and equal centered vectors. Conversely, adding a
common offset gives precisely the same result.
Positive epsilon matters: when $\epsilon=0$ on
nonconstant inputs, positive scale is also an
invariance.

For independent bounded integer lanes, the joint
output of LayerNorm and ReLU therefore has the
same exact class count as one consistent component
in the [overlapping pair-reader test](#overlapping-pair-readers-and-cycle-consistency).
If any ReLU lane is positive it fixes the common
offset. Otherwise the all-nonpositive box admits a
canonical representative found by subtracting its
minimum after translation to a nonnegative box.
For signed INT4 the count is $16^B-8^B$. On a wide
group the number of eliminable bits is much smaller
than the ReLU-only estimate. This result uses the
exact reader, not a claim that every finite
LayerNorm implementation realizes those classes.

**A finite-arithmetic certificate.** Consider the
signed INT4 domain at $B=128$. Direct FP32
summation, power-of-two averaging and subtraction
can form the centered vector exactly: the sum is
a bounded small integer and every centered value
is a small integer divided by 128. Use the same
positive finite scale $c$ for all lanes and
assume each published output is a rounded version
of $a_i=c z_i$ with relative error at most $u$
on nonzero values, with zero preserved. Unit gain
and zero bias are assumed for this finite result.
For example, one FP32 multiplication followed by
BF16 rounding meets $u<1/61$ when nonzero results
are in the normal finite range. This reasonable
precision bound does not require the approximation
to the reciprocal norm itself to be exact; it
requires that every lane use the same scale.

Restrict inputs to two fixed anchor lanes
$X_0=-8$ and $X_1=7$. Their exact scaled
outputs satisfy $a_0\le a_i\le a_1$ and
$a_0\le0\le a_1$. With $d=a_1-a_0>0$,
the ratio $r_i=(a_i-a_0)/d$ equals
$(X_i+8)/15$. Writing $e_i$ for the respective
rounding errors, the observed ratio differs by
$$
\left|\widehat r_i-r_i\right|=
\frac{|e_i-(1-r_i)e_0-r_i e_1|}
     {|d+e_1-e_0|}
\le\frac{2u}{1-u}.
$$
Multiply by 15 and round to the nearest integer to
recover $X_i+8$ whenever $u<1/61$. Thus at least
$16^{126}$ inputs remain distinguishable from the
finite normalized output alone, even though its
coordinate width is BF16. This is a distinguishability
proof. A physical implementation need not run the
ratio decoder to realize the lower bound.

In the rounded-observer common-code example,
where the largest late observation fiber has
$5^{128}$ values independent of $X$, this gives
at least $16^{126}5^{128}$ messages, or 802 bits
after rounding up. A 128-lane INT4 path still
requires four 32 B transactions even with an
arbitrary common code. This holds for the stated
FP32/BF16 order and exact observed normalization
output. If an actual graph only consumes a
coarser function of that output, the reader
contract must be traced again.

The finite condition is substantive. Even FP32
input and output alone do not ensure shift
invariance of an implementation. For example,
the binary32 vectors $(0,2)$ and
$(2^{24},2^{24}+2)$ have identical exact centered
values. In a two-term binary32 sum the second
sum is $2^{25}+2$, a halfway value that rounds
to $2^{25}$, and the computed centered values
become $(0,2)$ instead of $(-1,1)$. The example
does not apply to the bounded signed INT4
centering proof. It shows why the latter needs
an explicit arithmetic path and input domain
before drawing conclusions about a native kernel.

## When a downstream normalizer erases the activation scale

Consider a token with centered coordinates $a$ for
LayerNorm, or raw coordinates $a$ for RMSNorm.
A shared positive normalization multiplier is
$\alpha=1/\sqrt{V_1+\epsilon_1}$, with $V_1$ the
mean square of $a$. Let $v=\gamma\odot a$ include
the fixed lane gains, and assume no additive bias at
this stage. A symmetric dynamic per-token quantizer
with unrestricted positive scale uses
$M=\max_i|v_i|>0$, integer limit $Q$, and scale
$s=\alpha M/Q$. In exact arithmetic its integer
codes are therefore
$$
q_i=\operatorname{RNE}(Qv_i/M).
$$
They do not require $\alpha$. This identity only
removes normalization from the code calculation.
An observable returned scale or a consumer of the
dequantized value still needs its information.

Suppose the sole downstream path first applies a
bias-free matrix $W$ to the dequantized vector
$sq$, then normalizes. Put $z=Wq$ and let $P$
denote the centering projection for LayerNorm or
the identity for RMSNorm. Define
$V_2=\|Pz\|_2^2/\dim(z)>0$. The exact value of
the second normalization before affine parameters
is
$$
\frac{Pz}{\sqrt{V_2+\epsilon_2/s^2}}.
$$
This gives two distinct transformations. If
$\epsilon_2=0$, the whole path can omit the first
variance-dependent multiplier, its scale output
and materialization of the rescaled matrix result.
Centering at either stage and the dynamic maximum
for the quantizer still have to be performed.
If $\epsilon_2>0$, one can move the scalar effect
into the second denominator as
$\epsilon_{\rm eff}=\epsilon_2/s^2$. The scalar
information then remains required and must be
delivered; the per-element rescale of the matrix
result can still be avoided under the exact
arithmetic contract.

For a positive $\epsilon_2$ and a relative output
allowance $\tau$ at this second pre-affine result,
omitting $\epsilon_{\rm eff}$ has relative error
exactly $\sqrt{1+\epsilon_2/(s^2V_2)}-1$ in any
norm. The reference and candidate point in the
same direction. To check this part of the error
budget without computing $V_1$, take a certified
bound $A\ge\max_i|a_i|$. Then
$s^2\ge M^2/[Q^2(A^2+\epsilon_1)]$. A sufficient
test is
$$
\epsilon_2 Q^2(A^2+\epsilon_1)
\le M^2 V_2\,\tau(2+\tau).
$$
The test uses the maximum that the route already
needs, a bound on the unnormalized input, and the
second reduction. It requires a separately priced
fallback: if the first input has been discarded
when $V_2$ becomes known, the omitted scale cannot
in general be recovered. An early certified lower
bound on $V_2$ may permit the decision while the
original input is still readable. Alternatively,
reserve the original value or compute its required
variance while it is available. The clean algebraic
case can eliminate work; the late fallback case
can move that work or its state elsewhere.

**Finite codec guard.** If the reference's
represented normalized lanes are within
$\alpha M\eta$ of $\alpha v_i$ and $0\le\eta<1$,
their measured maximum is within the same absolute
error of $\alpha M$. The reference's exact ratio
formed from those represented lanes and their
maximum can differ from $Qv_i/M$ by at most
$2Q\eta/(1-\eta)$ pre-round units. Add a proved
bound on the arithmetic used to form either ratio.
Matching integer codes is guaranteed if the
distance of every ideal ratio to a half-integer
exceeds the total bound and the same clipping
rule is used. On a common integer lattice whose
maximum magnitude is the odd integer $m$, every
ratio is at distance at least $1/(2m)$ from a
half-integer: $2Qv_i$ in lattice units is even and
$(2j+1)m$ is odd. This is a sufficient block-level
margin, without a separate threshold scan. Matching
the downstream code sequence does not by itself
certify any later finite reassociation; that
reader needs its own arithmetic allowance.

A fixed additive bias, an unmatched residual,
or different scale factors on terms of one dot
product generally prevent this elimination.
An unmatched residual can change the direction
of the matrix output, so even zero-epsilon
normalization does not remove its effect.
A residual scaled by the same $s$ can be included
in the homogeneous path, and a constant offset
across a LayerNorm group is erased by $P$.
An external reader of the original magnitude
remains binding regardless of these identities.

The [pinned vLLM fused implementation](../../literature/papers/2026-vllm-dynamic-norm-quant-source.md)
is the relevant strong kernel control. It already
avoids materializing the normalized vector, but
computes RMS and live scale and supplies scale
metadata. The transformation above concerns
a further property of the **consumer path**:
when its output does not depend on that scale,
some arithmetic or metadata can be eliminated.
The vLLM source also has explicit casts, residual
variants and scale constraints. The identity
does not establish a valid rewrite for those paths
or a measured benefit on any accelerator.

## Which scale information attention still observes

For a quantized input token with positive scale $s$,
write one reference query or key projection as
$s u+b$. Its exact RMSNorm with positive epsilon
may be written as RMSNorm of $u+b/s$ with
$\epsilon/s^2$. A zero bias would make this
simpler. The scale may still be necessary for
both the bias and the effective epsilon, and
rotary embedding is applied after normalization.
The projection weight and bias order and the actual
arithmetic must be preserved. In particular,
a bias-free derivation does not establish a
rewrite for a biased projection.

The [pinned Wan implementation](../../literature/papers/2025-diffusers-wan-attention-source.md)
has biased Q, K and V projections, learned
modulation with an additive shift before the
projections, and query/key RMSNorm. The V branch
does not pass through that normalization. The
result is gated and added to a residual. Thus
the [homogeneous-path elimination](#when-a-downstream-normalizer-erases-the-activation-scale)
cannot delete the common scale across this
block. A Q/K-only relocation would have to
adjust the biases and epsilon while preserving
V's scales separately. In this implementation
the prospective optimization still needs to
demonstrate a reduced service count: multiplying
each bias by an inverse scale can cost as
much per lane as the original rescale.

**The scale equivalence of a normalized value
mixture.** Fix the query/key logits and their
support masks. For one query, let $p_j>0$
denote the softmax weight of each attended key
$j$, write each value as $s_jv_j$ with $s_j>0$,
and consider $Y=\sum_j p_j s_jv_j$. If the
only next consumer is a bias-free,
zero-epsilon normalization, positive scaling of
$Y$ is invisible. This does not make the
individual $s_j$ invisible. For two scale vectors
$s,s'$, equality of the normalized output for
all admissible nondegenerate values follows if
$s'_j/s_j$ is constant over the support.
Conversely, assuming that any two keys in the
support can supply independent centered
directions (or independent directions for
RMSNorm), set all other values to zero. A
nonconstant ratio on the two keys changes the
direction of the mixture, giving different
normalized outputs. This includes the case
where head width is at least three for
mean-centered directions. Consequently the
scales can drop only up to one common factor
per connected component of the graph that
joins keys co-attended by any query. Different
masked supports can give different components.
A positive epsilon, additive residual or raw
output reader may also retain those common
factors. This argument assumes logits are
held fixed, not altered by the candidate
value path.

There is an alternative exact placement:
$\operatorname{softmax}(\ell+\log s)$ applied
to the unscaled values gives $Y/\mu$, with
$\mu=\sum_j p_j s_j$. A scale-insensitive
next consumer can erase $\mu$. The placement
still needs the relative key scales and
additional logit service. It is not a free
replacement for value rescaling.

**A sufficient guard for a changed Q/K path.**
For a fixed query support, let $d_j$ be the
candidate-minus-reference logit error and let
$D=\max_j d_j-\min_j d_j$. Write $p,p'$ for
the two softmax vectors. Then
$$
\operatorname{TV}(p,p')\le\tanh(D/4)\le D/4.
$$
Indeed, the likelihood ratio is proportional
to $\exp(d_j)$. Before normalization these
multipliers lie between two positive endpoints
with ratio $R=\exp(D)$. For a fixed mean
multiplier, the maximum mean absolute
deviation occurs by concentrating the
multipliers at the two endpoints, by the
chord bound for absolute value. Maximizing
over the mean gives
$(\sqrt R-1)/(\sqrt R+1)$ for total variation.
A common logit error across the row therefore
costs nothing. Bounds on individual dot
errors can instead use the Q/K error norms
and original vector norms via Cauchy–Schwarz.
These checks do not require a second full
matrix product. Their summary reductions,
threshold decision and fallback still need
service before the attention consumer.

With reference values $V_j$, candidate values
$V'_j$, and $E_V=\max_j\|V'_j-V_j\|$, the
change in the attention output row is at most
$$
E_V+\operatorname{diam}(\{V_j\})
         \operatorname{TV}(p,p').
$$
The positive and negative probability
changes have equal total mass. Their two
normalized value mixtures lie in the convex
hull of the reference values; their separation
is at most its diameter. One may upper-bound
the diameter by $2\max_j\|V_j\|$ when a
cheap existing range summary is available.
The bound assumes an identical mask and charges
any arithmetic approximation in the dot products
and softmax. It controls the attention output,
not a later residual or a final task metric
without a separate propagation bound.

### A range certificate before the attention matrix product

Assume one query and its identical reference/candidate
mask. Let $q'=q+e$ be the candidate query and let
$k'_j=k_j+f_j$ be the candidate keys after all
upstream operations that define the QK operands,
including rotary embedding where applicable.
Before matrix rounding, the candidate logit error
at attended key $j$ is
$$
d_j=\frac{e^\top k_j+{q'}^\top f_j}{\sqrt{d}},
$$
where $d$ is the head width. Define the channel
widths $w_i$ of the reference keys and $u_i$ of
the key errors across the entire attended support.
Taking a difference of two logits gives the
pre-matrix certificate
$$
\operatorname{span}(d_j)
  \le\frac{\sum_i |e_i|w_i+\sum_i|q'_i|u_i}{\sqrt d}.
$$
Add an independently justified bound on the span
of any finite dot-product error omitted from this
expression. No second QK product is needed. The
width formula is optimal as a worst-case bound
given only independent coordinate boxes for both
sets: a pair of legal box corners can align each
difference with the corresponding signed
coefficient. Actual correlations may give a
smaller span.

To reduce the metadata, partition the channels
into groups $C_g$ and retain
$w_g=\max_{i\in C_g}w_i$ and
$u_g=\max_{i\in C_g}u_i$. Evaluate
$\sum_g(w_g\|e_{C_g}\|_1+
u_g\|q'_{C_g}\|_1)/\sqrt d$.
The query norms and quantization error can be
collected while forming the candidate codes.
The key statistics can be reused across queries
whose masks stay inside the certified support.
For an unclipped uniform quantizer with a known
step, the key error box can be obtained from the
step and arithmetic contract. Saturation or a
different scale layout needs a separate bound.
The group width generally still needs an
observation of extrema over keys; a single key's
maximum magnitude is not such an observation.
A true superset of the mask gives valid, potentially
loose widths.

Combining this $D$ with the
[attention output bound](#which-scale-information-attention-still-observes)
gives the sufficient local admission rule
$E_V+\operatorname{diam}(\{V_j\})D/4\le\tau$.
For head width 128, suppose a candidate changes
only a channel group where $\|e_{C_g}\|_1=1/8$
and the key width is at most $1/8$, with unchanged
keys and values. With value diameter at most two,
the error guarantee is
$1/(128\sqrt{128})<1/256$.
If the only available statistic for those key
channels is absolute magnitude at most four, the
symmetric box has width eight and the analogous
certificate is $1/(2\sqrt{128})$, which cannot
certify this same allowance. A large offset
shared by the keys is the reason for the
difference. These are design limits on a stated
class, not measured pass rates on Wan activations.

**Key tiling preserves an additional obligation.**
When metadata is per key tile, compute lower
and upper bounds on $d_j$ within each tile,
then use the largest upper bound minus the
smallest lower bound across the mask. Taking
only the maximum of the within-tile widths
is unsafe. Two tiles with constant but different
logit offsets each have zero local width, yet
the softmax changes their relative mass. A
per-tile certificate may retain absolute centers
or deliver a separately charged common-offset
correction before merging the softmax rows.
Without either, only a global width bound can
certify the common receiver.

The admission must finish before the candidate
replaces a needed query representation or
commits the matrix issue. If tile metadata arrive
late, the controller must bound the unseen tiles,
defer the issue with a charged reservation, or
use the exact higher-precision route. Computing
group widths, moving summaries and retaining a
fallback representation are all part of the
comparison. This is most plausible when key
metadata amortize over many queries and the
query-side reductions are reused from the
format conversion rather than added on the
critical port.

## Correcting tile-local key centers at the online merge

Let each key in tile $t$ be $k_j=r_j+c_t$,
with one center vector $c_t$ shared by that tile.
Compute the usual attention matrix product against
the residual keys $r_j$. For query $q$, its
missing logit offset on tile $t$ is
$\beta_t=q^\top c_t/\sqrt d$. It is constant
within the tile, but generally differs across tiles.
For an online softmax state $(m_t,l_t,n_t)$ consisting
of the local maximum, a sum of exponentials
relative to that maximum, and their value-weighted
sum, restore the offset by replacing $m_t$ with
$m_t+\beta_t$. Neither $l_t$ nor $n_t$ changes.
The [ordinary online merge](../../literature/papers/2022-dao-flashattention.md)
then yields precisely the attention on the original
keys in real arithmetic. It uses the corrected
tile maxima to set the relative mass of the tiles.
Broadcasting a correction to every score is
unnecessary for this exact state representation.

**Which center statistics are necessary.** Form a
graph of co-attended tiles: connect tiles appearing
together in some allowed query support. For each
connected component choose one reference center.
Define $C$ as the linear map on the admissible
query space that evaluates a spanning set of
within-component center differences. Additional
exact statistics need only determine $Cq$, not
all absolute $\beta_t$. If the existing query
summaries are $Pq$, the minimum number of new
linear scalar summaries is
$$
\operatorname{rank}\left(C|_{\ker P}\right),
$$
with the kernel restricted to the admissible
query space. A basis of the missing rows modulo
$P$ is sufficient, and a smaller linear summary
leaves two queries with identical statistics and
a different required center offset ratio.

This lower bound is for an interface that derives
center corrections from the summaries and known
centers. It also distinguishes actual softmax
outputs if it is required to correct arbitrary
admitted tile states: take equal local maxima
and positive masses on two tiles with independent
value outputs. The normalized mixture depends
strictly on their relative corrected offset.
If the rest of the implementation already
exposes equivalent information from the residual
matmul or the input distribution, it belongs
in the existing observation and can lower the
bound. A new arbitrary continuous encoding
or an unrelated online policy is outside the
linear scalar claim.

**A small scalar route.** Suppose centers are
constant on each of $g$ fixed channel groups.
The query statistics are then group sums, and
$\beta_t$ uses $g$ scalar multiply-add terms
per query and tile. Summing the groups uses
$d-g$ additions per query once, potentially
on the same producer path that computes
quantization metadata. A tile header holds
$g$ center coefficients. This avoids an
additional matrix product when $g$ is small
and the center basis is actually enforced.
Arbitrary vectors may instead require a full
center dot per tile. The per-row additional
work is $g$ terms per $wd$ terms of the main
QK product with $w$ keys per tile. This ratio
does not account for different ports, latency
or whether the scalar work fits before merge.

For example, with $d=w=128$, $g=4$ and exact
integer input units, a tile in which the
keys in each group fit a seven-unit radius
around a supported center can store the
residuals in symmetric INT4. A center at 31
can give original keys in $[24,38]$, outside
that INT4 domain. Four 32-bit coefficients
occupy 16 payload bytes, or one 32 B
aligned header. If the alternative stores
exact INT8 keys, the tile data are 16,384 B
before subtraction and 8,192 B after packing,
plus the header. The group correction is
four terms per 16,384 main-product terms.
These are data and service inventories,
requiring an array and memory path that
really pack the residual operands. When
both integer products and rebiasing are
exact in their accumulator range, an
integer reference score can be recovered
exactly before normalization. Applying
the shift to already rounded floating
maxima, exponentials and sums has a
different rounding order from adding it
to individual scores. That path needs a
finite-arithmetic bound, such as a bound
on implemented logit span and merge error,
before claiming matching output bits.

[SageAttention2](../../literature/papers/2025-zhang-sageattention2.md)
already removes a tensor-wide key mean by
softmax invariance and charges a query
block correction product. Per-tile
affine centering and its algebraic
rebiasing are not in themselves a
priority claim. The device decision
here is the required dimension and
arrival of the relative center summary
on the actual mask, with group-constrained
centers giving a concrete no-second-GEMM
control. If a global center already
allows the same format, the per-tile
metadata and correction would add
unnecessary service. Also, centers
must be known before residual encoding
or there must be a charged buffer or
replay to form the residuals.

## Writing narrow keys before a tile center is available

Consider a stream of integer coordinates in one
known lattice unit. A segment will be used with
one center $c$ and signed residuals in $[-R,R]$,
where $R\ge1$. The last coordinate determines
the segment extrema $l,u$. A center exists exactly
when $u-l\le2R$, in which case every integer
$c\in[u-R,l+R]$ is legal.

Even a promise that every finished segment has
width at most $2R$ need not allow a center to be
chosen at the first key. If the first value is $a$,
continuations attaining $a-2R$ and $a+2R$ are
separately admissible. Their legal center sets
are the singletons $a-R$ and $a+R$. Thus a
causal writer committed to an ordinary centered
residual cannot assign it with the same fixed
center in both continuations. Waiting to choose the
center does not require waiting to write a narrow
reversible record.

**Residue landing.** Pick an integer modulus
$M\ge2R+1$ and write $r_i=x_i\bmod M$ as each
item arrives. At segment closure publish one
legal center. At read time recover the ordinary
residual as the unique representative of
$r_i-c\pmod M$ in $[-R,R]$. The promised
diameter guarantees existence and no two
integers in the interval can differ by $M$.
For INT4, choosing $M=16$ and $R=7$ means
writing the low four bits and applying a
four-bit subtraction and signed interpretation after
the center is visible. This is reversible
transport of an admitted input, not a wraparound
of the intended matrix dot product.
The low codes give only a storage format
until the corresponding center is published.
The [relative-center correction](#correcting-tile-local-key-centers-at-the-online-merge)
still restores the logit offset across segments.

For a symbolwise irrevocable writer with no
prefix-dependent side record other than the
final extrema, $2R+1$ labels are necessary.
Take all $2R+1$ possible first values inside
one interval of width $2R$, and append the same
two endpoints in every history. They have
identical final extrema and different first
values, so their early labels must differ.
If the diameter bound fails, late extrema
alone cannot in general restore residues.
For example, with $M=16$ and endpoints 0
and 16, an earlier 0 and an earlier 16 can
leave the identical label and final extrema.
A fallback that discovers the violation
after losing the original values therefore
cannot recover the prematurely written
wide segment.

**Certification by admission instead of prediction.**
When a whole planned segment has no proven
diameter bound, handle complete incoming tokens
before irrevocable write. For each channel group,
test whether the updated extrema remain within
$2R$, and close the previous segment before
admitting a token that would violate the rule.
The previous residue records remain exact and
their center is now publishable. If the token
itself has too wide a group, it must take a
different representation instead of starting
an invalid narrow segment. A producer with
token extrema available can do this with a
bounded write latch; otherwise budget a raw
token so the check can complete before its
writes. This needs neither a full raw segment
nor reconstruction from a failed segment.
For tokens that are individually narrowable,
longest feasible prefixes give the minimum
number of contiguous narrow segments, also
with a maximum length constraint. Any first
segment of any other partition is no longer
than the greedy one; replacing it by the
greedy prefix only truncates or removes later
segments, preserving their validity. Apply the
same argument to the remaining suffix.

The count guarantee does not optimize the
physical schedule. Different segment centers
need separate softmax mass corrections, and
a matrix mode that pads each short segment
to a whole N tile can erase the storage and
service advantage. At 128 channels, the
pre-check latch can hold one 128 B INT8 token.
A one-segment, 128-token producer then writes
8,192 B of residues instead of retaining a
16,384 B raw tile just to compute a late
center. Both routes require metadata and
consumer access. The residue route charges
one narrow subtraction before forming GEMM
operands and the center-dependent merge.
It does not establish a faster schedule
against a valid fixed center, an exact
online pack already present, or a hardware
path without nibble packing. The distinction
is recovery of a late interpretation of an
early word, with an explicit admission rule
at the physical write.

## When lane packing can replace exact checkpoint state

At a fixed cut an encoder sees $X\in\mathbb F_q^n$.
One of $m$ later modes supplies $F_iX$ and requires
recovery of all of $X$. Every mode and every $X$
is admitted. Let $K_i=\ker F_i$ and set
$r=\max_i\dim K_i$. Conditioning on mode $i$ and
one value of $F_iX$ proves that at least $r$ symbols
are necessary even for nonlinear records. If
$m\le q$, this is attained by a common linear
record with no need for the encoder to know the mode.

To construct it, successively choose a row that
does not vanish identically on any nonzero
remaining kernel. In the $n$-dimensional dual
space each forbidden annihilator is a proper
subspace. A union of at most $q$ such subspaces
has at most $1+q(q^{n-1}-1)<q^n$ vectors
(the common zero is counted once), so a valid row
exists. Its measurement lowers the dimension
of every nonzero remaining kernel by one.
After $r$ rows all decoders can recover $X$.
This is the affine-state version of a classical
[multicast coding construction](../../literature/papers/2005-jaggi-multicast-network-coding.md).
It does not rely on the nested future
observations of the staggered-deadline
construction.

**Why batch semantics matter.** Over binary lanes,
take the three possible observations $x$, $y$,
$x+y$ of two independent bits $(x,y)$.
Each mode on its own needs one checkpoint bit.
Any two distinct pairs agree in one of the
three observations, so a single mode-blind
record requires two bits. Now gather two
lanes and identify the two $x$ bits and the
two $y$ bits with words in $\mathbb F_4$. If
the same mode applies to both lanes, write
$x+\omega y$ for fixed $\omega\notin\{0,1\}$.
Knowledge of $x$, $y$ or $x+y$ in both lanes
then determines both words. The common record
is two bits total rather than four. Multiplication
by the fixed constant in this two-bit format
uses only a fixed binary linear map.

If the two lane modes can vary independently,
any two unequal lane-pair histories can be
made to agree in both observations by selecting
a confusable mode separately in each lane. All
16 histories therefore need distinct records.
The optimal shared-mode packing does not
apply, despite the identical per-lane
observations and per-lane format budgets.

Even with one shared mode, suppose only the
first lane's observation is available by the
deadline for its exact output and the second
observation arrives later. Any two histories
with distinct first-lane values can be made
indistinguishable to that first reader in one
mode. Thus their common records must differ
irrespective of the second lane values.
For one fixed first-lane value, distinct
second-lane values are still confusable in
some shared mode at the later deadline.
Again the record needs four bits. This is
a timing obstruction, not a change of
arithmetic or an oracle mode budget.

**A technology-independent device prediction.**
At a matched exact mixed tensor cut, group
words across lanes only where the compiler can
establish both a common continuation mode
and joint availability by the earliest required
reader. For example, 128 such binary lanes
reduced to 128 retained bits instead of
256 need the same single 32 B transfer if
each record is aligned separately. Across
256 jointly admitted lanes the sizes are
32 B versus 64 B. The larger group can
remove an aligned transfer only if its
earliest readers and all necessary side
observations still meet the common service
calendar. Packing itself must be charged
for routing, mixing and inverse operations.
An earlier observation or a different
receiver that makes unbundled lanes recoverable
can also beat this proposed arrangement.

The separation requires full recovery of
the declared binary word before the
downstream computation. A reader that needs
only a smaller quotient can weaken the lower
bound; one needing different arithmetic can
rule out the linear code. This is a joint
effect of reader semantics, correlation of
modes, readiness and physical word size,
while the algebraic packing is standard.

## When a shared activation statistic cannot replace the exact record

In the [LTX format handoff archive](https://github.com/Vokerlee/tensor-inference-experiments/blob/3be5fd4114121f16e0d6298784eb4f2523c0a4a8/reports/statistics/2026-12-20-ltx-inplace-format-handoff/README.md),
the early reader observes E4M3 codes, their
panel scale and the original exact RMS statistic.
The actual BF16 word order still matters to a
later exact reader. All four archived cohorts
contain a witnessed swap of two different
BF16 words that preserves the ordered narrow
body and the exact sum of squares. This is
observed numerical evidence of a nontrivial
conditional fiber, even with the statistic
already available. It gives no reason to
suppose that the corresponding exact reader
occurs in the native graph.

A structural bound follows without treating
the global statistic as free positional
information. For each panel, partition
positions by their narrow code, with the
scale fixed. Within a class $u$ of size $n_u$,
let $n_{u,w}$ be the count of distinct raw
words $w$. Permuting the raw words within
each class preserves the ordered code
body, the raw histogram, the maximum used
for scaling and the exact sum of squares.
If the later reader needs every such
position, one fiber of the already available
observation contains at least
$$
\prod_u \frac{n_u!}{\prod_w n_{u,w}!}
$$
different required outputs. If the reader
demands only $k_u$ fixed positions of one
class, that factor becomes
$$
\sum_{\substack{0\le j_w\le n_{u,w}\\\sum_w j_w=k_u}}
 \frac{k_u!}{\prod_w j_w!}.
$$
Each term counts distinct words on the
selected positions and can be extended to
a permutation of the whole class. Other
classes and panels multiply as long as
permutations can be made independently
without violating the admitted domain.
This is a lower bound conditional on a
histogram; other raw assignments with the
same statistic can increase the fiber.
The invariant uses the exact RMS statistic
of the fixture or an independently certified
permutation-invariant finite implementation.

If the final exact reader can choose any
one of a family of position sets, with its
choice disclosed after writing the record,
and the late side information is identical
in all modes, the record must distinguish
the union of the queried positions. Two
sequences differing anywhere in that union
can be separated by some allowed reader.
Conversely recovering the union suffices.
Joint coding cannot count a single chosen
panel in advance when any of several panels
could be requested. This is a contrasting
case to the [lane-packing example](#when-lane-packing-can-replace-exact-checkpoint-state):
there the mode supplies a **different exact
observation**, whereas the same shared RMS
statistic here constrains magnitudes without
locating them.

**What the paid archive does establish.**
The
[reversible format replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/statistics/2026-12-20-ltx-reversible-format-layers/README.md)
restores original bits with a separate
remainder. In its aligned local split that
remainder and body can use the same total
bytes as raw BF16. The gain for one exact
panel at slow backing comes from putting
the right bytes on the right port, not
from inferring a word arrangement from RMS.
In the
[reader-disclosure calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/c2e8ece3449f28b353e81cf9d3a6412706e48348/reports/statistics/2026-12-20-ltx-disclosed-reader-frontier/README.md),
the first three publications are shared.
A future all-original reader requires
their exact remainders already in that
prefix. The early statistic cannot eliminate
them. The supplied descriptor can remove the
requirements for two suffix panels in the
one-reader branch, after disclosure.
At the matched four deadlines that changes
local capacity from 1,696 B to 1,536 B
against the stronger fixed search. At
the fastest all-reader target there is
no such improvement. Native graph
availability of that exact descriptor was
not established. The measured equality
of narrow codes and statistics therefore
supports the numerical obstruction and the
conditional timing comparison, but not a
claim that native LTX provides a free
early reader-selection capability.

## When matrix deadlines force intermediate retention

The same numerical contract can admit two different
storage requirements depending on when the intermediate
may first be consumed. Consider one serial matrix engine,
with two ordered chains of nonpreemptive jobs. Producer
job \(Q_j\) writes a record of aligned size \(b_j>0\);
receiver job \(P_j\) consumes it and frees the allocation
at completion. Each receiver is enabled at its producer's
completion and after the preceding receiver. Each producer
is enabled after the preceding producer, and inputs are
available at that point. The arena holds only these records,
including the current producer's reservation. Other state
must be budgeted separately. Times \(Q(j)\) and \(P(h)\)
are the sums of durations of the first \(j\) producers
and first \(h\) receivers, with \(P(0)=0\).

For capacity \(B\), let \(h_B(j)\) be the smallest
\(h\) in \(0,\ldots,j-1\) for which
\(\sum_{i=h+1}^{j} b_i\le B\). If none exists, the
capacity is infeasible. The earliest jointly attainable
producer completion times are
\[
  t_j(B)=Q(j)+P(h_B(j)).
\]
Any feasible schedule must already have consumed at least
\(h_B(j)\) records when producer \(j\) reserves space.
Both chains share the engine, so their required prefix
times add. The indices \(h_B(j)\) are nondecreasing
because enlarging the produced prefix adds positive bytes.
A fixed schedule runs exactly the receivers needed to
reach \(h_B(j)\) just before producer \(j\), then runs
the remaining receivers after the last producer.
This attains every lower bound at once and finishes
at total service time, with no idle slots.

Equivalently, for producer deadlines \(d_j\ge Q(j)\),
let \(H_j\) be the greatest \(h\le j-1\) satisfying
\(P(h)\le d_j-Q(j)\). The exact minimum capacity is
\[
  B_* = \max_j \sum_{i=H_j+1}^{j} b_i,
\]
provided the final deadline permits total service time.
With uniform unit jobs, zero producer slack forces storage
of every record, while producer slack \(j-1\) at stage
\(j\) permits a single record at a time. Both schedules
have the same final completion. These are deadlines on
intermediate producers, not a congestion penalty inferred
from the final completion alone.

A second obstruction comes from the graph: if every
receiver requires an additional vector operation depending
on all producer outputs, the records in this model cannot
be freed before that dependency clears and the peak is
their total size. Even absent producer deadlines, a
separate matrix engine would not remove that barrier.
A recurrence with a smaller state changes the graph and
record lifetimes. To substitute one, the numerical
contract must allow its reduction and rounding order.
A release decision using exact zero support must also
account for any full normalization needed to certify that
support.

The [DINOv3 reader-support replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fefea0260a65be8898048de4dfa38010146bd914/reports/statistics/2026-12-20-attention-rank-reader-retention/README.md)
priced ideal early value consumption for four observed
queries. Its [shared-matrix replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/49101a5b9b1862dcb256d0b14ee1f20bf6b8b7ec/reports/statistics/2026-12-20-attention-shared-zero-release/README.md)
included full normalization and a paced source on a
shared staging port. Relaxing the latter source cadence
removed the modeled storage advantage. Values in that
replay arrive separately from QK, so the formula does not
predict its byte counts. It identifies exactly what must
be established before transplanting the eager result:
receiver eligibility, producer slack and physical input
release. Under the ordered-chain assumptions a static
schedule already attains the bound. A useful selector
therefore needs an input-dependent change of an obligation,
a size or an eligibility time.

## When a score prefix can certify that a value has no reader

A numerical graph may forbid early execution of a
receiver while allowing an early proof that the receiver
will not read a particular operand. For a finite score
row, let \(S\) be the set of observed unmasked keys,
including key \(i\). In the contract “exact softmax,
then round the probability to a specified format,”
\[
  p_i \le u_i(S)=
  \frac{\exp(z_i)}{\sum_{k\in S}\exp(z_k)}.
\]
This is the sharp upper bound when unknown scores can
be arbitrarily negative: taking those scores to negative
infinity approaches it. Known lower bounds on unseen
scores add their exponential terms to the denominator
and sharpen the result. For round to nearest with ties
to even and least positive result \(a\), \(u_i(S)\le
a/2\) certifies zero. An unrounded softmax assigns positive
mass to every finite unmasked score. This result is therefore
a property of the specified recorded output format.
The test for a value panel is the conjunction for every
key in the panel and every query that can read it.

A cheaper sufficient test needs no prefix sum. Let
\(m_S=\max_{k\in S} z_k\). Then
\(u_i(S)\le \exp(z_i-m_S)\), giving a single gap
threshold. For a stable *rounded* implementation a
separate test uses an upper bound \(E\) for its exponential
on every argument at most
\(\operatorname{fl}(z_i-m_S)\). This holds for monotone
subtraction and a final max over the same scores. If
\(\exp(0)\) returns one and the denominator uses
nonnegative rounded additions preserving the lower bound
one, the quotient cannot exceed the numerator under
correctly rounded division. In particular, if the
specified exponential itself returns exact zero on that
interval, a subsequent finite reciprocal and product
also preserve the zero. A test using the final probability
rounding threshold alone requires accounting for
intermediate rounding, reciprocal approximation and the
guaranteed output format. Port retirement must separately
respect observed signed-zero behavior and exclude
nonfinite V inputs if removing the product would change
the result.

The bound depends on the state at a scheduled cut.
For the same two finite scores, seeing the low score
alone gives \(u_i=1\); seeing the higher score in the
prefix may give \(u_i\le a/2\). The final support
is the same in both orders, but the availability of
the certificate differs. For a shared value record the
retirement time is at least the last certificate among
its possible readers and the end of its mandatory write.
If this time follows the contested next write, knowledge
of final support does not relieve that capacity constraint.

The [DINOv3 probability/value replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/fefea0260a65be8898048de4dfa38010146bd914/reports/statistics/2026-12-20-attention-rank-reader-retention/README.md)
audited already-rounded probabilities for four queries.
The [shared-matrix calendar](https://github.com/Vokerlee/tensor-inference-experiments/blob/49101a5b9b1862dcb256d0b14ee1f20bf6b8b7ec/reports/statistics/2026-12-20-attention-shared-zero-release/README.md)
issued retirement flags after global normalization.
Neither observed final support nor this calendar
establishes that a prefix satisfies the test or that all
readers are covered. Prefix score margins, a documented
rounding path and a contested live interval are necessary
to assign architecture credit to the earlier signal.

## When a matrix prefix can retire a full ReLU tile

The score-prefix certificate uses the supremum of a
receiver quantity over feasible completions. The same
decision applies across a different matrix–vector
boundary. Consider an exact integer GEMM with no
overflow, followed by ReLU. At a fixed K cut, absorb
the completed prefix, bias and any already known tail
terms into \(s_{ij}\). In a fixed weight matrix, write
the unknown contribution to an output as
\(c_{ij}^{\mathsf T} u\), using one coordinate of \(u\)
per distinct still possible source value. For a known
set of legal continuations \(U\), the necessary and
sufficient condition for every output in a tile \(T\)
to equal zero on every continuation is
\[
  \max_{(i,j)\in T}\left(s_{ij}
       + \sup_{u\in U} c_{ij}^{\mathsf T}u\right)\le 0.
\]
The maximizers for different outputs need not agree.
One output with a positive feasible completion prevents
whole-tile elision under the exact output contract.
Any exact affine constraints among unknowns can be
substituted into the weight expressions before evaluating
the supremum. When the remaining source coordinates
range independently over integer intervals
\([\ell_r,h_r]\), the exact value is the sum of
\(c_{ij,r}h_r\) for nonnegative coefficients and
\(c_{ij,r}\ell_r\) for negative coefficients. Discrete
interval endpoints suffice because the objective is linear.

The identity of a source coordinate matters within each
output. Replacing two aliases of one scalar in \([0,7]\)
by independent operands, with coefficients \(+1,-1\),
changes the maximum tail contribution from zero to
seven. This is relevant where a layout actually maps
two terms of the same output to one source, as can occur
under replication at a boundary. Overlap between
different im2col windows alone does not make the
per-output maximum smaller. A fixed zero pad is a
known term and needs no dynamic test. In an exact
transform-domain route, substitute the input transform
and output reconstruction into the final spatial
preactivation before certifying negativity. The signs
of individual Winograd planes cannot certify it.
Finite transformed arithmetic requires an additional
enclosure for its actual rounding and saturation.

A lower-cost sufficient test can trade certificate power
for hardware simplicity. Suppose all remaining aligned
activation words satisfy certified bounds
\(|u_{ir}|\le r_i\) for each row and define
\(L_j=\sum_r |w_{rj}|\) for each fixed weight column
at the cut. For the tile it suffices to check
\[
  \max_{(i,j)\in T} s_{ij}
    + \left(\max_i r_i\right)\left(\max_j L_j\right)\le 0.
\]
Weight-side summaries can be supplied for a small set
of compile-time cuts. The activation-side range must
already be guaranteed, for example by the integer
format, or supplied by an observation before the K
tail. A maximum observed only on the prefix is
insufficient. Losing association between maxima can
reject valid candidates but cannot certify a wrong skip.

This yields a distinct architecture test from
[early support in attention](#when-a-score-prefix-can-certify-that-a-value-has-no-reader).
The certificate can suppress a whole remaining GEMM
command only at a schedulable K cut with visible partial
sums and a cancelable suffix. Without such a cut it
might still suppress an independently transferable
output record if a zero representation meets the next
reader's contract. Neither consequence follows from
scalar ReLU sparsity alone. Charge prefix publication,
the flag or zero record, and any suffix work that
serves another tile before comparing with the fixed
convolution routes.

## How late threshold selection limits local publication

Suppose a matrix prefix produces an integer vector
\(s\) in the independent box \([\ell,h]\), and a
later mode asks only whether \(s\le t^q\) componentwise.
This is the factorized whole-tile guard when
\(t^q_{ij}\) is the negated maximum contribution
of the remaining work for mode \(q\). Assume the
mode is not yet visible when the record is published,
the record is the only access to \(s\), and any mode
can be requested for any prefix. Drop thresholds
below the lower endpoint in any coordinate, as
their answer is always false, and clip the others
to \(h\).

Let \(\mathcal M\) be the distinct componentwise
minima of subsets of the clipped menu, including
the empty minimum \(h\). The exact minimum
fixed-length record is
\[
  \left\lceil\log_2 |\mathcal M|\right\rceil
\]
bits. For a prefix \(s\), intersect all threshold
boxes whose answers are true and represent the
intersection by its upper corner \(v(s)\).
Then \(s\le v(s)\). A mode has a true answer
exactly when \(v(s)\le t^q\): this follows from
the definition in one direction and transitivity
in the other. Conversely, for any \(v\in\mathcal M\)
the prefix \(s=v\) is legal. The family of thresholds
that contain it includes the subset defining \(v\)
and all its members are at least \(v\); their minimum
is exactly \(v\). Distinct corners therefore induce
distinct answer patterns. The record must separate
them, and indexing the corners attains the bound.
On a restricted input set only the corners reached
by its legal prefixes need be counted.

For \(m\) distinct nested proper thresholds the
count is at most \(m+1\): publishing the first
accepted mode in sorted order, or “none,” suffices.
With \(m\) independent binary lanes, a threshold
can require zero in one distinct lane and allow
either value in the others. All \(2^m\) answer
patterns occur and the record needs \(m\) bits.
The individual decisions and the menu size are
the same in both examples. The ordering relations,
not the size of one decision, govern the record.

The nested case also gives a streaming construction.
Each lane computes its own first accepting mode,
then a maximum across the lane indices gives the
tile index. If each lane is already emitted, this
avoids a second accumulator read and can keep the
running state in one small index. It does not avoid
visiting the last relevant lane in the worst case:
an as-yet unseen lane may change the result from
accepted to refused. Binary search or a comparator
tree per lane still has a service cost. An
aligned write is saved only if the resulting record
and its access state fit a smaller quantum and fit
the [guard's decision window](SERVICE.md#when-a-gemm-guard-pays-for-exposing-a-partial-sum).
For a general menu the exact bit bound gives no
guarantee of a fast implementation. A refusal may
also require the underlying partial sum for continuing
the computation, independently of the size of the
observation record.

## When sum and difference share an error observation

Late receiver choices can share a certificate because
they preserve a common error quantity, even if their
numerical thresholds are not ordered uniformly across
inputs. Let paired preactivations be \(x,y\), apply
ReLU \(\phi\) separately, and change only \(y\) to
\(y+e\). In exact receiver arithmetic the changes of
\(\phi(x)+\phi(y)\) and \(\phi(x)-\phi(y)\)
are \(d\) and \(-d\), where
\(d=\phi(y+e)-\phi(y)\). Thus a single norm
\(b=\lVert d\rVert\) suffices for both numerator
comparisons. With later nonzero reference norms
\(D_+,D_-\) and tolerances \(\tau_+,\tau_-\), accepting
both reduces to \(b\le \min(\tau_+D_+,\tau_-D_-)\).
At equal tolerances the difference budget is at most
the sum budget for the Euclidean norm, since the
two reference ReLU outputs have nonnegative inner
product. At different tolerances the ordering can
change with the input. With \(\tau_-/\tau_+=8\)
and positive denominators, the difference budget
is tighter precisely if \(D_+/D_->8\).
A finite receiver that separately rounds the merge
needs a rounding enclosure beyond the common
increment \(d\). A rounded zero reference also needs
its own defined absolute criterion.

Neither the local preactivation norm nor the two-branch
version generally collapses to this statistic. For
\(y=(1,-2)\), local deviations \((0,2)\) and
\((1,0)\) have local norms two and one, but ReLU
deviation norms zero and one. Choosing absolute
budgets \(1.5\) locally and \(0.5\) after ReLU makes
the two contracts incomparable. With two changed
branches and post-ReLU increments \(d_x,d_y\),
the squared sum and difference norms are
\[
  \lVert d_x\rVert_2^2+\lVert d_y\rVert_2^2
       \ \pm\ 2\langle d_x,d_y\rangle .
\]
Changing only the sign of one nonzero increment can
reverse which receiver is sensitive while preserving
both branch norms. Their joint maximum depends on
the absolute inner product. The required shared
quantity thus changes with the number of approximate
branches and the sign of their interaction.

For the [Wan diagnostic](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e44fd29129970875ceaab98cb053e8989cfc0ff/reports/statistics/2026-12-17-learned-wan-receiver-admission/README.md),
the one-wide-branch comparison already identifies the
shared absolute numerator when the finite wide graph
is the reference. An ideal dyadic reference can also
assign an error to the wide branch. The analysis above
distinguishes the case in which a single numerator
is sufficient and the denominator order changes, from
the case in which the joint numerator itself changes.
In the [paid observation replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e44fd29129970875ceaab98cb053e8989cfc0ff/reports/statistics/2026-12-20-wan-causal-prefix/README.md),
the wide prefix produces neither the future signed
narrow error nor an exact reference denominator before
the commit. Replacing that export by a scalar sufficient
for *already known* numerators would not solve this
information problem. A useful local observer would
need a justified early bound on the joint numerator
and scale, or a reference contract that supplies a
known scale. It must still match the best fixed mask.

## Joint uncertainty in reference magnitude and error

A relative-error certificate can fail because it combines
two extreme values that cannot occur together. Let an
early observation determine a set \(U\) of possible
pairs \((z,e)\) at the receiver, where \(z\) is the
reference and \(e\) its signed deviation. For a scalar
reference of known positive sign, relative tolerance
\(\tau\) is guaranteed exactly when the two support
values
\[
  \sup_{(z,e)\in U}(e-\tau z)
  \quad\text{and}\quad
  \sup_{(z,e)\in U}(-e-\tau z)
\]
are both nonpositive. If the set is a prefix pair plus
a sum of independent group sets, each support value
is the prefix term plus the sum of the group support
values for that direction. This follows by maximizing
separable linear forms over the product of feasible
group choices. A joint set is essential if e.g. one
adaptive scale ties choices across groups; treating
those choices as independent can enlarge the support.
A known negative sign uses \(-z\) as the denominator.
If the sign is unknown, split by sign and apply the
specified zero-reference rule separately.

The pair set \(\{(1,1),(10,10)\}\) passes tolerance
one, while the two marginal intervals give maximum
error ten against minimum scale one. The pair set
\(\{(1,10),(10,1)\}\) has the same marginals and
fails. Hence tightening each marginal to its exact
support is insufficient in general. This is a question
about the correlation of numeric continuations,
independent of how many bits encode the final flag.

For a vector reference, fix a witness \(w\), known
at the decision cut, with dual norm at most one.
The condition \(\lVert e\rVert\le\tau w^{\mathsf T}z\)
is sufficient since \(w^{\mathsf T}z\le\lVert z\rVert\).
For a prefix and independent group sets \(U_g\),
one computable sufficient test is
\[
  \lVert e_0\rVert-\tau w^{\mathsf T}z_0+
  \sum_g \sup_{(z_g,e_g)\in U_g}
     (\lVert e_g\rVert-\tau w^{\mathsf T}z_g)\le 0.
\]
The triangle inequality justifies the aggregation,
while each group keeps its error and reference
coupled. This is tight for suitable aligned groups
with a common reference direction and maximizing
error sign. It can fail on rotated or canceling
vectors. Nonlinear receivers require group sets
at their outputs or a verified affine region and
a charged remainder. A positive scale lower bound
is still needed if the contract forbids zero-reference
evaluation.

This suggests a comparison at a specific hardware
cut. With a fixed weight cohort and a fixed
quantizer mode, the compiler can provide tables of
the two scalar supports for certified source sets,
such as quantization cells in a finite lattice.
Table lookup and accumulation can then consume
metadata already arriving with the cohort. There
is no saving if the cell assignments become known
only by running the skipped computation, if the
table needs one entry per full dynamic input, or
if the directional scan misses the physical
commit. The test uses no extra matrix product in
the case where those tables already fit and the
source sets are available.

In the [Wan paid-prefix replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/2e44fd29129970875ceaab98cb053e8989cfc0ff/reports/statistics/2026-12-20-wan-causal-prefix/README.md)
there is no established such early paired group
description. Full prefix export leaves future narrow
deviations undetermined. This derivation specifies
which additional early data could improve the
certificate and why separate error and scale
summaries may fail, even if a later diagnostic
provides both exact numbers. It does not show
that a new table fits or passes on those inputs.

## Exact relative guards from quantization cell endpoints

For a fixed uniform quantizer \(Q\), let an already
known interval \(I\) enclose each input in a K group.
For a scalar dot product with static weights, reference
\(z=z_0+\sum_k w_k x_k>0\), and deviation
\(e=e_0+\sum_k w_k(Q(x_k)-x_k)\), robust relative
admission is exactly the two sign tests of the
[joint-uncertainty criterion](#joint-uncertainty-in-reference-magnitude-and-error).
With independent inputs and the same interval for
every lane in this group, a static output column
needs only two coefficient sums:
\(W_+=\sum_{w_k>0} w_k\) and
\(W_-=\sum_{w_k<0}|w_k|\).
For \(\sigma\in\{-1,1\}\), the group's exact support is
\[
  W_+ \sup_{x\in I} \{\sigma(Q(x)-x)-\tau x\}
  +W_- \sup_{x\in I} \{-\sigma(Q(x)-x)+\tau x\}.
\]
Add the known prefix term \(\sigma e_0-\tau z_0\)
and the supports of other independent groups.
An analogous minimum from the coefficient sums
checks the assumed reference sign. Different
intervals need separate cohorts. Shared source values
must instead use their aggregate coefficients.

Each supremum has the form \(\sup(AQ(x)+Bx)\).
On a cell of a round-to-nearest uniform quantizer
with saturation, the expression is affine in \(x\).
The extreme attainable input values of that cell
therefore suffice, including the two clipped outer
cells. On a common uniform input lattice with
quantizer step an integer multiple of input spacing,
full interior cells of the same center parity are
translates by twice the step \(\Delta\).
Nearest-even endpoint inclusion repeats under that
translation, and the objective changes by the
constant \(2\Delta(A+B)\). Only the first and
last full cell of each parity can maximize over
complete cells, along with the endpoint and saturated
cells. This gives a constant-size calculation or
a small range-indexed lookup for the four support
values. Without the common lattice, enumerating
attainable cell endpoints is valid but the
parity reduction needs a separate proof.

For example, the scalar reference \(z=x\) with
integer inputs \(9\le x\le15\) and step eight
has maximum relative error \(4/12=1/3\), attained
at the tie \(x=12\). Its exact separate marginal
bounds give \(4/9\). A tolerance of \(3/8\)
therefore accepts by the joint test and rejects
by the marginal test. If the same static site also
admits \(1\le x\le3\), that second cohort
rounds to zero with relative error one. A global
static guarantee over the site must then refuse
the narrow mode. An existing early tag that
distinguishes the two certified ranges permits the
conditional choice. A compile-time-known range
belongs in the fixed comparison and supplies no
adaptation benefit.

The example establishes a construction, not a
model-level frequency or speedup. It requires
known weight signs and exact arithmetic, a certified
range and fixed scale before the decision, and
an independently issuable suffix. Source metadata
must be available at that cut. Computing the range
with an extra late scan can spend the saving.
When mapping several scalar guards to a physical
output quantum, every changed lane must meet its
required numerical contract. The stored coefficient
sums and comparison work belong in the resource
budget.

## What an absolute-max scale reveals about a guard

[VS-Quant](../../literature/papers/2021-dai-vs-quant.md)
establishes dynamic maximum-derived activation scales
as prior art. A scale of that kind bounds magnitudes
but need not distinguish two inputs with very different
receiver errors. For symmetric four-bit codes
\(-7,\ldots,7\) and step eight, take
\[
  x=(56,8,9),\qquad x'=(56,9,8),\qquad w=(1,1,-7).
\]
Both blocks have maximum magnitude 56 and quantize
to \((56,8,8)\) after dequantization. They also share
the exact range, histogram and RMS. The narrow dot
product is eight in both cases. The exact products
are one and nine, giving relative errors seven and
\(1/9\). A tolerance of \(1/8\) separates them.
The single bit identifying which of the last two
positions contains nine suffices on this two-block
family. No function of the common scale, narrow
payload and permutation-invariant statistics can
give the exact admission decision on both. A safe
controller using only those fields must refuse both,
just as a matched fixed choice must. The obstruction
exists even for this positive-valued example.

The exact maximum, if retained without rounding,
does give a stronger support calculation than a
plain magnitude bound. Condition on the scale and
on the narrow codes. Each original lane has a
quantization-cell interval \(I_i\) clipped to
\([-M,M]\), and legality additionally requires
one lane to attain \(M\) or \(-M\). Let
\(U_0=\sum_i\max_{x_i\in I_i} c_i x_i\) be
the independent box support of a weight query
\(c\). For a candidate anchor \((i,a)\)
with \(a\in\{-M,M\}\cap I_i\), enforcing that
anchor changes the support by replacing the
maximizing term for lane \(i\) with \(c_i a\).
The exact support over all legal original blocks
is therefore
\[
  U_0-\min_{(i,a)}
  \left(\max_{x_i\in I_i} c_i x_i-c_i a\right).
\]
Each term corresponds to an attainable block,
assuming the cells contain independent discrete
values apart from the maximum constraint. An
empty anchor list means the given header and
payload are inconsistent. Knowing the anchor
index restricts the minimization, but still does
not resolve the swap in the example, which
keeps the anchor fixed. If the stored scale
only buckets the maximum, substitute the
preimage of that bucket; exact equality to
one value is then unjustified.

At an aligned transfer boundary the extra bit can
be free in payload rounding or can force a larger
record. For a hypothetical packer with 256 B
transactions, a raw K128 BF16 record uses 256 B.
A proposed K128 INT4 body uses 64 B before its
header. With a one-byte byte-aligned header,
three 65 B bodies fit one transaction and four
do not. Spending another byte per record does
not change that packing count. An isolated
record still occupies a full transaction in this
model. This calculation assumes a separate
packer and says nothing about native INT4
issue or the hardware's actual alignment
rules. If *only* the scale is available at the
format decision, the cell support itself cannot
be evaluated yet. A useful observation must
preserve a position-sensitive fact before the
format commit and have a priced path.

## Which positional distinctions the graph requires

Suppose an observer reveals the exact multiset of
values in each of several source groups but hides
their assignment to source coordinates. Each
assignment in a group is legal and different groups
can permute independently. Let \(W\) be the stacked
linear receiver map after composing any exact gather,
transforms and fixed linear operators up to the
chosen comparison cut. Fold repeated reads of a
single source value into one source column. Constants
and padding contribute no unknown columns.

For a group with at least two distinct observed
values, its order is irrelevant to exact \(Wx\)
if and only if all columns of \(W\) in that group
are equal. Sufficiency follows because the group
then contributes one column times the group sum.
For necessity, exchange unequal values \(a,b\)
between positions \(i,j\); the difference is
\((a-b)(W_i-W_j)\). This also characterizes the
coarsest compile-time partition for exact recovery
using one sum per group for arbitrary inputs:
merge positions with identical stacked columns.
A receiver that only compares one projected output
can instead use equality in that projection. Another
nonlinear receiver may identify further outputs;
the statement concerns the declared linear cut.

Even when the order remains ambiguous, its exact
linear support is available if the multisets are
known. For a direction \(v\), sort the coefficients
\(v^{\mathsf T}W_i\) and the given values in each
group in the same order to maximize, or opposite
orders to minimize. Exchanging any inverted pair
cannot decrease the maximum, so the rearrangement
bound is attainable. Independent groups add their
bounds. For a fixed narrow result \(q\) and scalar
reference \(z=v^{\mathsf T}Wx>0\), relative-error
tolerance \(0\le\tau<1\) holds on all assignments
exactly when the extreme references are inside
\([q/(1+\tau),q/(1-\tau)]\). This statement assumes
exact arithmetic and the same \(q\) on all those
assignments. A code-preserving permutation of
original values provides such a fixed result.

For instance, on a one-dimensional stride-one
convolution whose kernel is \((1,1)\), a histogram
of one two-element window suffices to recover the
first output. The same source pair is not generally
interchangeable when a shifted output also reads
only the second position. Stacking the two outputs
makes the two source columns different. Thus grouping
must be based on all live readers, including
overlapping windows and side branches. Checking
only the current arithmetic tile can remove positional
information needed later.

For implicit im2col, compose the gather with the
per-window weight map. For Winograd with exact
transforms and reconstruction, compose the input
transform, the linear operator determined by the
fixed transformed weights, and the output transform.
If both implement the same spatial convolution,
on the same sources and cut the stacked source
columns agree. The criterion is then independent
of layout. It does not predict equal thresholds
on intermediate transformed coordinates, identical
finite rounding or identical times at which groups
become visible. The
[matched Wan gather replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f9c210540b0b9ce3a2e0bc592498a28373933b9c/reports/statistics/2026-12-20-wan-gather-grants/README.md)
prices different source reads and deadlines.
It motivates separate physical checks and does
not verify arithmetic equivalence for this result.

An architecture can exploit a compiler-derived group
only if its sum or multiset is actually available
before the relevant decision. The code-preserving
[LTX swaps](#when-a-shared-activation-statistic-cannot-replace-the-exact-record)
are evidence of ambiguous positions, not evidence
that a full multiset can be produced cheaply.
The result gives an exact compiler test for
an existing source grouping and an exact numerical
limit if the grouping hides distinguishable columns.

## Exact minimax loss from due-time linear summaries

The scalar mathematical fact behind this limit is
classical optimal recovery for symmetric convex
sets, as discussed by
[Foucart and Liao](../../literature/papers/2024-foucart-radius-information.md).
For the architecture question, take centered source
values \(|x_i|\le a_i\) and linear reader outputs
\(w_j^{\mathsf T}x\). Fix an observation schedule.
By reader \(j\)'s deadline it sees only
\(y_j=S_j x+\eta_j\), with adversarial errors
\(|\eta_{j,k}|\le b_{j,k}\) independent of source
choices in the robust model. A known source center,
if present, can be subtracted and restored separately.
With maximum absolute error over the readers, the
exact minimum worst-case error over arbitrary
individual decoders is
\[
  \max_j \min_{\lambda}
  \left(\sum_i a_i
      |w_{j,i}-(S_j^{\mathsf T}\lambda)_i|
      +\sum_k b_{j,k}|\lambda_k|\right).
\]
For the upper bound use \(\lambda^{\mathsf T}y_j\)
for each reader and take the support of the two
boxes. For the lower bound choose any state
\((x,\eta_j)\) with \(S_jx+\eta_j=0\).
Its negation is also legal and causes the same
observation. At least one of the opposite outputs
incurs error at least \(|w_j^{\mathsf T}x|\).
Maximizing under the box and equality constraints
has the displayed dual minimum by linear-program
duality. Taking the maximum over readers is valid
even if different reader bounds have different
worst inputs. Reusing the same observation to serve
many readers changes its cost and arrival, not
this numerical lower bound for a fixed schedule.

For disjoint group sums and no noise, the per-group
coefficient is a weighted median of the target
row's coefficients using radii \(a_i\) as weights.
Put another way, one applies a reduced weight
matrix directly to the group sums. Known noise
radius \(b\) on a sum simply adds weight \(b\)
at coefficient zero in that median problem.
Approximation of stored weights or finite evaluation
requires another accounted enclosure. If the
observation error is deterministic rounding of
\(S_jx\), the adversarial box gives a sufficient
bound. Its lower bound may no longer be valid
because some paired extremizers might be absent.

For overlapping windows with weights \((1,1)\),
suppose the two required outputs are
\(x_1+x_2\) and \(x_2+x_3\), with \(|x_i|\le a\).
Timely records \(x_1+x_2\) and \(x_3\) recover
the first exactly and incur minimax error \(a\)
on the second. The pair \((a,-a,0),(-a,a,0)\)
produces the same records with opposite second
outputs. Later publication of \(x_2\) restores
only the second reader if it arrives by its
deadline. If it arrives late, either retain an
earlier positional record or accept error at
least \(a\). For a nonzero finitely supported
filter with full spatial convolution outputs,
two distinct positions of the same input channel
have distinct columns whenever that channel affects
an output. A nonzero finitely supported impulse
response cannot equal a distinct translate of
itself. Thus overlap can limit exact group sums
even for uniform weights, while the minimax formula
allows approximate grouping when the contract
provides slack.

This test evaluates the representation at its
actual cut and deadline. Candidate observations
include existing tap sums, a newly materialized
group or a raw coordinate forwarded only to a
later branch. The respective records can differ
in payload width, number of reads and shared
lifetime. A candidate numerical pass is not
a physical win unless its reduced computation
or retained records remove a real allocation or
issue at identical reader deadlines.

## Exact fast and backing alphabets for staged readers

For a fixed cut let the early reader need a value
\(s=A(x)\), and the later reader need \(t=T(x)\)
in addition to any already delivered output that
it can actually access. Both outputs are exact.
Write one local record and one backing record
from \(x\). The early reader cannot access backing
by its deadline. The late reader can use both
records, or their available continuations. For
each possible \(s\), let \(f_s\) be the number of
distinct late values compatible with \(s\). The
minimum local alphabet with a backing alphabet of
size \(B\ge1\) is
\[
  L_*(B)=\sum_s \left\lceil f_s/B\right\rceil .
\]
Distinct early results require disjoint local labels.
Within one early result, each local label may
combine with at most \(B\) backing labels to
distinguish late values. Conversely, enumerate the
\(f_s\) late values and put the quotient on
division of the rank by \(B\) in the local record,
together with its early class. Put the remainder
in backing. The construction is an information
bound with unrestricted encoding and decoding.
Tables, indexing and reassembly still need
a schedulable implementation.

Thus the total-product bound \(LB\ge\sum_s f_s\)
and the early bound \(L\ge |\{s\}|\) can both
hold for an infeasible layout. Two independent
\(M\)-ary integer operands \(u,v\), with early
\(s=u+v\) and late \(t=v\), give
\(f_s=\min(s+1,2M-1-s)\) for
\(s=0,\ldots,2M-2\).
For \(M=4\) and \(B=2\), the two weaker bounds
permit eight local labels. The exact minimum is
ten, so a three-bit local field fails. For \(n\)
independent pairs the fibers multiply. With
no backing the local count is \(M^{2n}\).
With \(M^n\) backing labels it falls to
\((2M-1)^n\). Early and late can then be
served by the sum and the separately available
second operand. With only the sum available at
the late deadline, a full-width ambiguity
remains at the middle sum.

If \(v\) is already a live input to another branch
and promised to arrive by the late deadline, it
can replace the newly written backing record.
This removes the new backing write, but its
live storage and any additional routing or read
service must remain in the comparison. If it is
available before the early deadline, the admissible
fixed plans change as well: for example, retaining
only \(u\) and computing the early sum using
\(v\) may be smaller than storing the sum.
If neither future availability guarantee holds,
the necessary backing history must be paid.
Once the early local record is freed, any later
decoder requiring it must have separately
retained its content. A late value \(t=v\) carried
verbatim by a promised path is one case that
does not require that retention.

Physical alignment can suppress the logical gain.
In a model with a 256 B transaction and 16-bit
unsigned operands, separately transferring the
128 exact 17-bit sums takes two beats, the same
as both 128-element raw operands together.
A 256-pair group crosses the step: 544 B of sums
round to 768 B, while the two raw vectors total
1,024 B. These are modeled bytes. Whether using
two groups at once is legal depends on early
release deadlines, arrival, and simultaneous
backing and staging. A lowering must compare a
fixed plan using raw retention, earliest legal
reuse, and rereads on the same ports.

The
[LTX reversible-record replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9d057be3314d8341e3ee5a36bed8dfc1911574c1/reports/statistics/2026-12-20-ltx-reversible-format-layers/README.md)
already demonstrates the separate physical issue.
The early body uses 160 B and the exact sidecar
96 B after local alignment, equaling raw 256 B.
It can win only by moving less traffic on a
slow backing port at a tight local budget.
The one-exact-panel replay at 4 B/tick gains
64.35 modeled ticks on the winning budgets;
the six-panel comparisons and 32 B/tick cases
do not establish the same choice. The
[SDXL shortcut replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/f4db534a116831a381e0125d49cddf7c96b6b2d3/reports/statistics/2026-12-20-sdxl-shortcut-frontier/README.md)
prices a different already-backed original:
spilling the projected result then costs as
much traffic as rereading the raw source.
These illustrate the importance of accounting for
the existing path, without validating the
abstract quotient/remainder code.

## Several deadlines constrain different parts of a record

Suppose a fixed reader sequence requires progressively
more exact outputs. Make a tree whose level \(i\)
identifies the joint tuple of all outputs due through
reader \(i\), starting at level zero. Thus a child
refines its parent's required information. A local
label is readable by reader zero. Between readers
\(i-1\) and \(i\), fixed issue slots can deliver
an additional symbol of alphabet size \(B_i\).
Earlier symbols remain accessible. The full history
is known to the encoder, schedules and reader
deadlines are fixed, and the symbols are the only
observations of that history.

For a node \(v\) at level \(i\), let \(N(v)\)
be the minimum number of received prefixes assigned
to that node, including prefixes already
distinguishing different future continuations.
A leaf needs one. The exact recursion is
\[
  N(v)=
  \left\lceil
     \frac{\sum_{u\text{ child of }v}N(u)}{B_{i+1}}
  \right\rceil,
  \qquad
  L_* = \sum_{v\text{ at level }0} N(v).
\]
Different children need disjoint extended
prefixes at the next deadline, and a prefix
extends in at most \(B_{i+1}\) ways. Conversely,
allocate the required extended prefixes of each
child from that parent's available slots and
repeat downward. Multiple prefixes identifying
the same current output are legal and can carry
information about later outputs. The two-reader
case is the
[local/backing alphabet theorem](#exact-fast-and-backing-alphabets-for-staged-readers).

For a single early output, four possible middle
outputs, and two final refinements of each
middle output, window alphabets \((4,2)\) let
the local label remain constant. With \((2,4)\)
the same three total bits leave a two-label
local requirement, since only two middle
outputs can be delivered per local label.
Thus the total traffic and the last deadline
do not characterize capacity. When a later
alphabet factors, moving a factor to an earlier
window never increases the required local
record in this model: write that factor of
the later symbol as part of the earlier
symbol and ignore it until needed. This
monotonicity assumes space to keep the early
symbol and a source ready to send it, with
no competing use for the earlier slots.

To apply the bound to a physical calendar, assign
\(B_i\) from the data-bearing payload that
actually arrives in that interval, after command,
alignment and prior ownership constraints. The
model does not grant hidden information in an
unpriced timing or address choice. Using optimistic
window alphabets proves a lower bound. Attainment
on the device requires a concrete encoding and
delivery calendar, retained head state, and
backing writes when the bits do not already
exist. In the
[Wan command-splitting control](SERVICE.md#when-splitting-dma-commands-cannot-replace-early-visibility),
for instance, a split must fit \(2g+h\le6\)
at the fixed target while an internal progress
event fits under \(s+h\le6\). The recursion
does not reproduce that schedule. It explains
what may change when those charged release
rules open different early data windows without
changing total payload.

## Partial Winograd publication and its continuation state

The \(F(2\times2,3\times3)\) basis given by
[Lavin and Gray, equations 7–8](../../literature/papers/2016-lavin-fast-convolution.md)
uses rows of \(B^{\mathsf T}\) with input forms
\(d_0-d_2,\ d_1+d_2,\ d_2-d_1,\ d_1-d_3\).
Write \(m_{pq}\) for the corresponding two-dimensional
product after its complete channel reduction.
The two inverse rows have supports
\(I_0=\{0,1,2\}\) and \(I_1=\{1,2,3\}\).
Output \((a,b)\) reads exactly the plane positions
\(I_a\times I_b\) in this lowering for generic
nonzero transformed filters. A subset of output
positions needs the union of its plane supports.
The first corner can therefore issue its nine
planes when the corresponding spatial \(3\times3\)
window is ready, without waiting for the fourth
row or column. The first output row needs twelve
planes. The full tile needs sixteen. A hardware
barrier at all sixteen planes is a scheduling and
visibility choice for this graph.

If the first corner has been emitted and the
first nine planes are the only completed ones,
eight of them still contribute to later outputs.
They can instead be reduced to the three partial
inverse outputs of the unfinished positions.
The corresponding linear map has rank three.
For the three remaining outputs in row order,
positions \((0,1)\) and \((1,0)\) isolate the first
and second rows from the third; position \((1,1)\)
then establishes a nonzero third row. The early
corner does not lower that residual rank, since
it alone reads \((0,0)\). After publishing the
first output row with exactly its twelve planes
computed, eight planes remain live under direct
retention, but two independent partial inverse
outputs suffice. The two bottom rows distinguish
positions \((1,0)\) and \((1,3)\), and the earlier
outputs cannot replace them. The rank statements
are minimum state dimensions for linear
continuations on independent plane variables,
without replay. They hold for exact arithmetic.
Possible filter zeros or restricted plane domains
can reduce requirements. Bit-exact rounded
implementations must validate the changed
inverse summation order; word width and range
growth need separate accounting.

This supplies a comparison for a fixed-height
matrix issue. Suppose the reduction has \(C\)
input channels, the array accepts \(K\) per
fixed-cost issue, transformed planes cannot
share their issue, and both plans use matched
output batches. A Winograd corner requires
\(9\lceil C/K\rceil\) issue fragments while the
direct corner requires \(\lceil9C/K\rceil\).
The former is never smaller in this model,
even though Winograd can reuse planes to finish
the full tile. If all four direct corners need
separate matched batches, the full comparison is
\(16\lceil C/K\rceil\) against
\(4\lceil9C/K\rceil\). At \(K=128,C=32\) these
conditional counts are 16 against 12; at
\(K=128,C=64\) they are 16 against 20. A direct
first corner with transformed execution of the
other three uses nine direct tap products and
fifteen distinct transformed planes per input
channel, before adding transform cost. It avoids
the early transform path but gives up sharing.
Other routes that pack planes, batch different
spatial rows, or charge a variable-length
fragment have a different count.

An architecture can therefore expose early
spatial outputs without fusing or discarding
the entire transform route. It needs distinct
plane release, bounded staging for the partial
inverse outputs, and a matched numerical
contract. The
[Wan terminal-tail audit](SERVICE.md#the-terminal-reader-sets-the-paid-crossover-in-wan)
covers a temporal convolution with distinct
frame arrivals and a mandatory inverse/receiver
tail. It does not evaluate these spatial counts.
It illustrates the remaining physical question:
publication only helps when the new partial
output is on a contested reader path, and the
tail does not restore the eliminated service.

## Finite-width cost of streaming the partial inverse

For the [spatial Winograd cuts](#partial-winograd-publication-and-its-continuation-state),
consider exact symmetric INT4 source values and
weights with absolute bounds \(X,W\le 7\).
Use \(G'=2G\) rather than rounding transformed
filters. The two-dimensional transformed product
after channel reduction is then four times its
usual value, and division by four is applied only
to each complete spatial output. The partial
inverse sums must retain the scaled integer
numerators. They need not individually be
divisible by four.

Every row of \(B^{\mathsf T}\) has absolute
coefficient sum two. The row absolute sums of
\(G'\) are \((2,3,3,2)\); denote them by
\(g_p\). For \(C\) input channels,
\[
 |(B^{\mathsf T}dB)_{pq}|\le4X,\qquad
 |(G'wG'^{\mathsf T})_{pq}|\le g_p g_q W,\qquad
 |m'_{pq}|\le4 C X W g_p g_q.
\]
The bounds on the transformed operands are
attainable for suitable input patches and filters.
The exact transformed operands therefore need up
to signed six and seven bits for \(X=W=7\),
respectively. An exact native INT4 product path
for the original operands cannot be assumed
for the planes. A separate narrower quantizer
would change the numerical contract.

For the first corner's nine-plane cut, the
two adjacent partial inverse outputs have
bound \(192 C X W\) and the opposite corner
bound \(144 C X W\). This follows by summing
the plane bounds over the inverse row support
intersection. The two partial inverse outputs
after the first row cut each have bound
\(192 C X W\). All intermediate inverse
accumulations, including complete outputs before
the final division, fit the uniform bound
\(256 C X W\). At \(C=128,X=W=7\),
the latter is 1,605,632 and fits signed 22 bits.
Thus conventional signed 32-bit accumulator
words suffice for the exact proposed example.
An actual device must also support the
transformed operand formats and the
corresponding signed products.

A serial construction routes each returned plane
vector to the spatial output accumulators with
nonzero inverse coefficients, then frees that
plane's temporary address. At most four 32-bit
output vectors and one 32-bit plane temporary
are live, including the early output before
delivery. For N128, this is 2,560 B on this
result-side subgraph, excluding unrelated input,
weight and movement state. After the first output
is delivered the three continuation vectors take
1,536 B. A representation keeping eight
separate N128 plane vectors across the same
cut needs 4,096 B for those alone. This is a
real reduction against plane retention in the
declared serial model, not a lower bound against
recomputation or a compiler that already streams
the inverse. The simple unscheduled arithmetic
count is 32 vector additions/subtractions
to combine the four nine-plane outputs, versus
24 for the standard separable inverse on an
all-ready tile. Overlap, update bandwidth and
serialization determine the relevant exposed cost.

Widening operands also narrows the claim about
GEMM issue. If a proposed device can hold a
constant byte width per issue and the exact
direct and transformed values respectively use
packed four-bit and byte operands, take
\(K_{\mathrm{direct}}=2K_{\mathrm{transformed}}\)
for comparison. In the large-channel limit of
the fixed-batch model the original 36:16 scalar
product ratio then becomes a 36:32 ratio of
ideal issue work, before input/output transforms
or weight delivery. Early- and final-deadline
predictions use the ceilings at the actual
channel count. This comparison assumes both
integer modes exist and can feed the same
N width. It is not a measured cycle ratio
and cannot be inferred from compressed file sizes.

## When a descriptor comparison can prove information insufficiency

Fix the candidate actions, numerical contract,
resources and deadline. For input history \(x\),
let \(F(x)\) be the actions or prefixes that
can meet the complete contract. If a
controller observes only \(o(x)\) at the cut,
a guaranteed decision for a class of
observationally equal histories exists
exactly when
\[
  \bigcap_{x:o(x)=z} F(x)\ne\varnothing.
\]
Here every history retains its own future
continuation when testing a prefix, as in
the [route compatibility criterion](SERVICE.md#how-much-early-route-information-a-common-layout-needs).
A trained rule choosing an inadmissible
action is not itself a witness of an empty
intersection. If the observed keys are
distinct for every archived history, any
finite hindsight oracle can be expressed
as a lookup keyed by those observations.
That lookup says nothing about identifying
a suitable action on a new history.

The [Wan cache-depth study](https://github.com/Vokerlee/tensor-inference-experiments/blob/362b39767adda1a0f55d2cde86e07955769afe3a/reports/statistics/2026-12-20-wan-cache-phase-formats/README.md)
has 72 held entries at 36 paired sites.
Inspection of its archived case metadata
shows that every held key
\((\text{layer},\text{temporal pair},\text{position},
\text{cache depth})\) occurs exactly once.
Each layer has one depth-one and one
depth-two call. Dropping depth gives
exactly two entries per site. The replay's
trained tables deliberately restrict usable
site information and do not specialize
on the held positions. The difference
between tables with and without depth
is therefore a test of these fitted
policies. It does not show that the
full early metadata is mathematically
insufficient. A retrospective table
of all four key fields could reproduce
the priced per-input oracle on these
72 cases with the same latch. That table
would use held outcomes, so it would not
be a prediction or a valid deployment
baseline.

Both results matter. The original
same-site conflict proves a limitation
when the depth field is ignored at the
earlier deadline; depth is already
known before the production decision.
The held tables that use depth show
more numerical violations under the
testing split, so they do not justify
deploying this feature as a stand-alone
classifier. The claimed 101/105
summed-tick gap is the room between a
depth-blind hindsight plan and a
per-input oracle in this archive.
It is not a lower bound on the value
of inspecting activations given all
available compiler and controller
metadata. To establish a missing input
observable, compare histories with the
same full **legally accessible**
observation and incompatible acceptable
actions, or prove that a class of
certified unseen continuations contains
that obstruction. Replay more positions
with distinct keys does not by itself
supply this comparison.

## Repeated early descriptors at one Wan site

The [independent same-depth replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/9f625cf7a37a99a35d96eef64f1561a13cb38185/reports/statistics/2026-12-21-wan-same-depth-transfer/README.md)
adds the missing repeated keys to the previous
[finite descriptor comparison](#when-a-descriptor-comparison-can-prove-information-insufficiency).
It fixes layer 14, temporal pair zero, spatial
position zero and the menu of eight suffix masks,
then pairs the vtest and bear clips at each of
two depths. Within each pair, the checkpoint,
tensor and cache geometry and site agree, but
the captured activation and clip hashes differ.
The hosted replay reproduces the original two
vtest cases and prices the same 32 B descriptor
reservation and one-tick latch for the oracle.

For each paired key, choose the common deadline
as the slower individually optimal completion
on the paid calendar. For the local 1/256
contract, the fixed common plan is wide at 121
modeled ticks for both depth-one and depth-two
pairs. The paid optima are respectively
112 and 121, and 117 and 121. For the contract
requiring all three readouts at 1/32, the
depth-one pair has a common four-narrow-packet
mask at 117, versus paid optima 117 and 109.
The depth-two pair shares wide at 121 against
120 and 121. Thus all four exact-action
intersections are nonempty at the paired worst
targets. This defeats the proposed witness of
a new early observation for **that** objective
at the preselected site. It does not show
that a rule using only this key matches both
individual paid-optimal completions: the best
common mask at each paired key is slower than
the faster member, even with no observation
charge assigned to that common mask.

This distinction fixes the next comparison.
A common real-time deadline, a pair of tighter
input-specific deadlines, and sustained cycle
rate are three separate claims. Independent
calendar sums give a potential time benefit
for a per-input observer. They do not prove
that a pipeline slot is freed, nor that any
new signal can achieve the oracle's choice.
On the other hand, an unchanged worst bound
does not refute a gain in shared throughput
if earlier releases unblock other work.
The evidence covers two known clips, one
preselected site, two exact local contracts
and a finite inherited menu.

## Combining independent Winograd planes in a wider K issue

For an exact spatial \(F(2\times2,3\times3)\)
tile, write one output lane's sixteen completed
channel reductions as \(p_{ij}\). In the
[Lavin–Gray inverse](../../literature/papers/2016-lavin-fast-convolution.md)
the output column attached to plane \((i,j)\)
is \(v_i\otimes v_j\), with
\[
 v_0=(1,0),\quad v_1=(1,1),\quad
 v_2=(1,-1),\quad v_3=(0,-1).
\]
Let \(A\) be the matrix of these sixteen columns.
A widened K issue can concatenate two complete
plane operands and return an exact signed sum
of their two channel reductions, without returning
the two separately. More generally, suppose each
issue publishes one linear form with support at
most two planes and the returned forms are rows
of \(B\). The exact output condition for independent
real plane variables is
\(\ker B\subseteq\ker A\), or equivalently
\(\operatorname{row}(A)\subseteq\operatorname{row}(B)\),
even if the decoder itself is allowed to be nonlinear.

In this model **eleven issues are necessary and
sufficient**. Make a support graph on the sixteen
planes, with one edge for a two-plane form and a
single-vertex mark for a one-plane form. For a
connected component on \(s\) planes, connectivity
needs at least \(s-1\) forms. A component of one
needs its one form because the corresponding
output column is nonzero. A component of two
cannot save a form since every pair of columns
of \(A\) is linearly independent. Thus any
saving component needs at least three planes
and saves at most one issue. At most five
components can save an issue, giving eleven
as the lower bound. This proof includes overlapping
issue supports, and excludes unsupported columns
by the exact output condition.

For attainment observe that \(v_1=v_0-v_3\).
For every fixed \(i\), combine the three
planes with \(j=0,1,3\) by publishing
\(p_{i0}+p_{i1}\) and \(p_{i3}-p_{i1}\).
Apply the inverse using the columns
\(v_i\otimes v_0\) and \(v_i\otimes v_3\).
This gives eight forms for four disjoint triples.
Of the four remaining planes with \(j=2\),
combine the triple \(i=0,1,3\) in the same
way along the other axis, and leave
\(p_{22}\) as a singleton. This gives
eleven forms with only \(+1\) and \(-1\)
coefficients. The construction uses twenty-one
plane-equivalent channel reductions because
one plane in each triple is used twice.
It reduces issue count on the wider array
by spending more individual products, not
by reducing the algebraic multiplication
count of Winograd.

The first spatial corner needs only five
of these forms: the first form for each of
\(i=0,1,2\), the first form for the remaining
column's triple, and \(p_{22}\).
None uses a source outside its early
\(3\times3\) window, because all those
plane coordinates are in \(I_0\times I_0\).
At least five forms are necessary for the
corner in this model since its inverse
reads nine distinct planes. The full
and early counts are thus attained by
the same construction.

Two plane operands can occupy successive
halves of one K issue by concatenating
the activation rows and the matching signed
weight rows. Exactness assumes shared
fixed-point scaling or a separately proved
scale reconciliation before this
accumulation. In the [finite integer model](#finite-width-cost-of-streaming-the-partial-inverse),
flipping a transformed weight sign still
fits the declared bounds and summing two
complete plane results increases the
per-issue accumulator bound by at most
a factor of two. This needs one extra
headroom bit, not an assumption that
the products are FP32-equivalent or
that distinct dynamic scales can be
combined for free. The argument does not
cover changing the bilinear Winograd basis,
quantized finite domains with extra
dependencies, or an architecture that
can already return multiple independent
accumulators in one issue.

## Paired planes in higher-dimensional Winograd tiles

Let \(d\ge1\) be the number of spatial or
temporal axes using the same separable exact
\(F(2,3)\) basis. Its inverse columns are
products \(v_{i_1}\otimes\cdots\otimes v_{i_d}\)
of the four one-axis columns in the
[two-plane construction](#combining-independent-winograd-planes-in-a-wider-k-issue).
Distinct columns are pairwise noncollinear
over the reals: proportional nonzero
rank-one tensors must have proportional
factors in each axis, and the basis columns
are pairwise noncollinear. The previous
support-component argument thus applies
with \(N=4^d\) independent plane values.
At most one issue can be saved per
component, and any saving component
contains at least three planes. The
lower bound is \(N-\lfloor N/3\rfloor\).

For an attaining layout, in every line
along the last axis combine indices
0, 1 and 3 into two forms using
\(v_1=v_0-v_3\). All leftovers have
last coordinate 2. Repeat on the
other axes, leaving one singleton
at the all-2 index. This partitions
the planes into \(t=(4^d-1)/3\)
triples and one singleton, and
attains \(2t+1\) issues. There
are \(4^d+t\) plane operand uses.
For the first output corner in all
axes, the inverse support consists
of the \(3^d\) coordinates with indices
0, 1 and 2. At each recursive group
the first form uses only 0 and 1 and
contributes with \(v_0\); the other
uses index 3 and does not contribute
to this corner. Thus the number of
necessary forms is
\(3^{d-1}+\cdots+3+1+1=(3^d+1)/2\).
This attains the lower bound from
the corner's \(3^d\) active columns
and at most two plane operands per issue.
The same construction therefore
gives 43 completed issues and 14 to
the first corner for a three-axis
tile when each paired reduction
fits one issue. This includes
spatial and temporal axes only
under the matched tensor-product
basis and exact plane arithmetic.

## Which early inverse state is needed for late partner choices

The
[late-partner reconstruction](FORMAT.md#selecting-the-last-plane-partner-after-the-early-issue)
can retain fewer than all early composite
products. Let \(x\) collect the independent
early forms for one lane, let \(Sx\) be
the state already retained and accessible,
and let \(D_mx\) be the correction for
late mode \(m\). Assume all declared
modes are possible for the same linear
early domain and the early record cannot
depend on the eventual mode. An additional
linear record must have dimension at least
\[
  \operatorname{rank}
  \begin{bmatrix}S\\D_{m_1}\\\vdots\\D_{m_k}\end{bmatrix}
  -\operatorname{rank} S .
\]
The bound is attained by keeping one
coordinate for each basis row needed
to extend the row space of \(S\)
to that stacked row space. Necessity
follows since a vector in the kernel
of the retained observations must
be in the kernel of every later
required correction. This is a linear
dimension claim. Finite word encoding,
arithmetic widths, or correlations
between modes and feasible values
can change the implemented storage cost.

For the first corner of the paired
two-dimensional tile, write
\(x=(X_0,X_1,X_2,X_c,P)\) for
the three early paired forms along rows,
the early paired form of column two,
and the singleton \(p_{22}\).
After both scheduled updates from
the singleton, the four default
partial output accumulators are
\[
\begin{aligned}
 y_{00}&=X_0+X_1+X_2+X_c+P,\
 y_{01}&=-X_c-P,\
 y_{10}&=X_1-X_2-P,\
 y_{11}&=P .
\end{aligned}
\]
These rows have rank four and the
unobserved direction is
\((-2,1,1,0,0)\).
Switching row-triplet partner choices
with indicators \(m_0,m_1,m_2\)
adds corrections
\(\sum_i m_i X_i\) to \(y_{01}\)
and \(m_1 X_1-m_2 X_2\) to \(y_{11}\).
The correction vanishes on the
unobserved direction if and only
if the three indicators are all
equal. A switch of the column-two
triplet depends on \(X_c\), which
is already known from \(y_{01},y_{11}\).
If the three row-triplet modes
are always shared, the live four
accumulators therefore suffice.
If the allowed choices contain a
nonuniform pattern, one extra
coordinate is necessary and
sufficient. For example, retain
\(X_0\), and reconstruct the other
two row forms from their sum and
difference using exact division by
two on the known lattice.

If \(y_{00}\) is no longer accessible
at partner selection, the retained
rank drops to three. Arbitrary
independent switches then need
two coordinates, since the four
switches together can recover
the four early paired forms, and
\(P\) is already in \(y_{11}\).
For a shared row-triplet switch
one coordinate, such as the early
sum \(X_0+X_1+X_2\), is sufficient.
Keeping the external early output
in a live egress buffer can recover
the four-accumulator result only
when there is legal service to
reread it, and before later updates
overwrite the other needed partial
sums. If late updates have already
begun, their contributions must
be separately available or the
checkpoint must use a different
state. One additional N128
32-bit coordinate is 512 B under
that declared representation.
Modes can thus reopen a state
requirement that does not exist
in the fixed-partner
[13-tick calendar](ARCHITECTURE.md#a-conditional-thirteen-tick-paired-plane-calendar).

## When a quantizer can cross a linear transform exactly

Consider two placements of nearest-even rounding in an
otherwise exact graph: immediately before a linear expansion
\(T\) or immediately after it. Let \(D_x\) and \(D_z\)
be positive diagonal matrices of fixed quantization steps
at its input and output. Write the real input as \(D_x u\),
and normalize the transform to \(M=D_z^{-1}TD_x\).
Let \(r\) round each coordinate to a nearest integer
without saturation. Stack all observing linear readers
into \(P\), and set \(B=P D_z\). Their two output maps
are
\[
  B M r(u) \qquad\text{and}\qquad B r(Mu).
\]
An identical additive offset at the readers cancels.

**Exact criterion on the unrestricted real domain.**
For each nonzero row of \(M\), orient its first nonzero
entry positively. Include the same sign in the associated
column of \(B\). Group equal oriented rows and sum
their signed columns. The two output maps agree for all
\(u\) if and only if every group whose oriented row is
not a standard basis vector has zero summed column.
Zero rows impose no condition. In particular a visible
nonzero group involving two or more input coordinates
prevents an exact change of placement. So does a visible
gain along a single axis unless it is a unit gain in
the normalized coordinates.

To prove necessity, let \(B r(Mu)-B M r(u)\) be
identically zero. Include the input rounders with
rows equal to basis vectors and columns from \(-BM\)
in this expression. The sign convention uses odd
rounding, including at ties. Group the resulting finite
sum by row direction. For a fixed unit direction \(v\),
write its distinct positive gains as \(a\) and their
summed columns as \(b_a\). Each component of the sum
along that direction has jumps on
\[
      v^\mathsf{T}u=(k+1/2)/a,\qquad k\in\mathbb Z .
\]
The largest gain \(a_*\) has an isolated first positive
threshold \(1/(2a_*)\) among the parallel terms.
One can cross it at a point outside the thresholds
from other directions. Indeed the latter intersect its
hyperplane in proper subspaces, and they are locally
finite. The jump of the whole sum there is \(b_{a_*}\).
It must vanish. Removing that group and repeating shows
that every signed sum in the enlarged expression is zero.
In particular, every non-basis row group of \(M\)
has zero summed column. For sufficiency, canceled row
groups contribute to neither output map. For each
remaining normalized basis row, rounding commutes
with copying that input coordinate. This proof includes
the chosen tie rule and does not rely on testing samples.

**Finite domain and tolerance.** On a bounded or
discrete input domain the global necessity argument
applies only when its crossing is accessible. A local
certificate uses any two attainable inputs with the
same pre-transform codes. Let their post-transform
rounded values, at the input to all remaining
readers, be \(z^-,z^+\). A deterministic common
receiver \(R\) receives the same pre-transform
state for both inputs if it has no other varying
input. At least one error from moving the rounding
is at least
\[
       \tfrac12\, \|R(z^+)-R(z^-)\|.
\]
This follows from the triangle inequality and also
holds for nonlinear vector operations. Under the
linear model, if the only crossing is one oriented
row group then the difference is its summed column
in the normalized units above. A continuation
which annihilates that jump makes this certificate
zero. A second reader seeing the jump reinstates
the bound. The bounded-domain certificate requires
two attainable inputs with the claimed full common
state. It is not a sufficient tolerance test.

**Application to Winograd.** In the usual F(2,3)
input transform each one-dimensional input row
uses two distinct tap coordinates. In two dimensions
the rows are tensor products, and the sixteen rows
are nonzero, distinct up to sign and involve four
coordinates each. Rescaling input and output by
positive steps preserves those supports and does
not make distinct rows parallel. For a nonzero
fixed kernel, the exact product and inverse are
linear readers of the transformed inputs. At least
one transformed input has a nonzero observing
column because convolution by that kernel is
not identically zero. Hence quantizing raw window
elements before this transform cannot reproduce
transform-plane rounding universally under this
fixed-scale model. The same raw quantization can
be reused across implicit im2col windows because
gather rows have one nonzero entry and can copy
the matching scale. Zero padding corresponds to a
zero row. A Winograd path with early input codes
can still meet a shared output tolerance. Its
numerical acceptance and its extra transform code
width, traffic and service are separate claims.

## Exact rounding-transfer error on a finite code cell

Fix an early code \(c\). Suppose the legal input
cell \(X_c\) is the Cartesian product of finite,
nonempty coordinate sets with extrema \(\ell_i,h_i\).
For independent source lattices and componentwise
fixed-scale quantization this holds by intersection
of each lattice with its rounding bin, including
the specified tie rule. The early route produces
one fixed output vector \(y_c\) on this cell.
Write \(F(u)\) for the late route evaluated on
the actual source input \(u\in X_c\).

**Endpoint test.** For an output coordinate
\(j\), suppose there is a known orientation
\(\sigma_{ji}\in\{-1,1\}\) in which \(F_j\)
is nondecreasing in every source coordinate \(i\).
Choose \(v_j^+\) by taking \(h_i\) for positive
sign and \(\ell_i\) for negative sign. Choose
\(v_j^-\) with the opposite endpoints. These
vertices are admissible and give the exact range
endpoints by coordinatewise monotonicity.
The resulting worst-case absolute coordinate
error is
\[
  \sup_{u\in X_c}\|F(u)-y_c\|_\infty
  =
  \max_j\max\{
       |F_j(v_j^-)-(y_c)_j|,
       |F_j(v_j^+)-(y_c)_j|
    \}.
\]
Each coordinate can use different vertices.
The identity exchanges two finite maxima.
For a positive fixed tolerance \(\epsilon_j\)
per coordinate, also test the same expression
with each absolute difference divided by
\(\epsilon_j\). The criterion is then necessary
and sufficient for all coordinate tolerances.
An input-dependent relative denominator is
a separate comparison. Outputs sharing an
orientation can share the endpoint evaluations.

For \(F(u)=B r(Mu)\), a sufficient condition
is that all nonzero terms \(B_{jk}M_{ki}\) have
the same sign for each \((j,i)\). Each rounded
term is coordinatewise monotone with that
sign, since \(r\) is nondecreasing. More
generally on a scalarized acyclic graph,
give an edge a sign when its operation is
monotone in that argument throughout the
admitted region. Corners are exact when
all paths from source \(i\) to output \(j\)
agree in sign. To verify the sufficient
condition, propagate the set of possible sign
products in topological order, multiplying
edge signs and taking unions at a join. An
unproved sign must be treated conservatively.
The argument uses induction on the acyclic
graph. It allows monotone nonlinearities such
as a rectifier, maximum or saturation, and
includes multiple readers. A later vector
operation which mixes signs can invalidate
the certificate. The condition neither requires
independent intermediate values nor claims that
a mixed path sign rules out true monotonicity.

**Both shortcuts can fail when signs conflict.**
On the reachable cell
\(X_0=\{-1/2,-1/4,0,1/4,1/2\}\) of a
unit-step nearest-even early code, take
\(F(u)=r(4u)-2r(2u)\) and \(y_0=0\).
Both endpoints give zero, while \(1/4\)
gives one. The independent intervals for
the two rounded terms give error at most
four. Evaluating the five points gives exact
worst error one. Such correlation is common
to the two descendants of the same source,
so treating their exact local ranges as
independent can reject an admissible route.

**Physical consequence.** Use the exact cell
test to decide whether the early stored state
is sufficient for a stated receiver tolerance.
The reachability of the two vertices matters:
the argument can overprice a joint source set
that couples coordinates, even if the product
enclosure guarantees an upper bound. An early
state can save window bytes and increase bytes
after an integer transform. Its tighter
numerical certificate opens a candidate in the
[physical comparison](ARCHITECTURE.md#when-the-same-error-budget-favors-different-cut-placements);
it supplies neither the widths nor their service.

## When a finite code cell needs a small correction message

**Mixed signs.** For output \(F_j\) in a
finite product cell, let \(J_j\) contain
the coordinates for which the
[monotonicity certificate](#exact-rounding-transfer-error-on-a-finite-code-cell)
does not establish an orientation.
Condition on every assignment to
\(J_j\). The other coordinates retain
their orientations. Their two corners
are attainable with that assignment.
Taking the smallest and largest across
conditionings gives the exact output
extrema. The count of endpoint
evaluations is at most
\(2\prod_{i\in J_j}|X_i|\).
This is useful when the uncertain
support is small, irrespective of how
many coordinates are known to be
monotone. It also handles a conflict
between two descendants of one
source without treating those
descendants as independent. It does
not promise a useful cost when
\(J_j\) includes most inputs.

**Minimum scalar message.** Suppose
the receiver knows the early code
and needs one integer output with
integer absolute tolerance \(d\ge0\).
For the current early cell, let
\(Y\) be the attainable integer
outputs of the reference. The
encoder may see the full input,
and each message can decode to
any permitted integer output.
If all integers are permitted,
the minimum alphabet is the
minimum number of intervals of
\(2d+1\) consecutive integers
covering \(Y\).
Starting with the least uncovered
\(y\), emit a label with decoded
output \(y+d\) and cover through
\(y+2d\). Repeat. The selected
leftmost points are more than
\(2d\) apart, so a valid label
cannot serve two of them. The
greedy cover and this lower
certificate have the same size.
If the format bounds the output
to an integer interval containing
\(Y\), one may clamp any chosen
center into it without increasing
error. Other decoder restrictions
can increase the required alphabet.

There is an exact count without
enumerating all output values when
\(Y=[L,H]\cap\mathbb Z\).
It is \(\lceil(H-L+1)/(2d+1)\rceil\).
A sufficient way to prove this
contiguity is to connect the
attainable inputs by steps
between adjacent coordinate
values, and prove that every
step changes the scalar output
by at most one unit. A path
between its two attained
extrema then visits every
integer between them. The
conditional corner test can
provide the endpoints.
If outputs form an attainable
Cartesian product and each
coordinate has its own tolerance,
the minimum number of joint labels
is the product of the scalar
counts. Encode each coordinate
with its scalar cover. For
necessity take the Cartesian
product of the scalar separated
points. Two different tuples
differ in at least one coordinate
by more than its allowed
double tolerance. Correlated
outputs need not attain this
product. For a known early
code with a fixed-width
auxiliary record, take the
base-two ceiling logarithm
of the applicable alphabet.
If one width must cover many
early codes, use their maximum
alphabet since the decoder
already knows which code it has.

**Causality of the label.** A
late arithmetic or vector result
can make the optimal label cheap,
but only after it becomes
available. With a fixed cover,
a prefix can commit when all
its attainable reference outputs
are assigned the same label. If
different labels remain possible,
the selected encoder has to
keep enough state to disambiguate
or use a different cover. When
determining whether a label can
be committed independently of
the cover, check whether one
allowed decoded value satisfies
all remaining possible outputs.
Knowledge of the alphabet size
alone does not make the message
available before an irreversible
storage decision.

**Constructed case.** Take four
independent coordinates each in
\(\{-2,-1,0,1,2\}\) in the
zero cell of a step-four
nearest-even early quantizer.
A reference dot of four unit
weights followed by a rectifier
has output
\[
  F(u)=\max(0,\textstyle\sum_{i=1}^{4}r(u_i/2)).
\]
Every integer from zero through
four is attained. The early
zero reconstruction misses some
outputs at tolerance one, and
any single decoded value fails
because zero and four are
four units apart. Two values
suffice: decode to one for
outputs up to two, and to three
for outputs from three to four.
The one-bit signal can be
generated by a running integer
sum and a threshold test,
without materializing the four
reference codes. The sum after
\(j\) terms has remaining
range \([S_j-(4-j),S_j+(4-j)]\).
The label is ready when this
interval is entirely at most
two or entirely at least
three. Rectifying does not
change which side of that
positive threshold applies.
At a prefix containing only
zeros up to the penultimate
term, the label is already
known, while a prefix with
sum two at that time still
has both possible labels.

The example compares three
placements. Keeping only the
early code violates the
common tolerance. Keeping an
early code and the additional
bit meets it if the producer
can afford the accumulation,
deadline and access event.
Keeping the late state preserves
the reference but may reserve
more memory. A late-fused
implementation could also
emit the same bit. Any
claimed advantage must come
from which producer can obtain
and deliver it in time, not
from counting the bit for
only one candidate.

## When a smaller correction needs a later read

Consider a scalar reference \(S=\sum_i x_i\),
where the contributions range independently
over integer intervals \([a_i,b_i]\). Let
\(w_i=b_i-a_i\). One observation reveals a whole
contribution and gives no information about
other contributions. At a prefix with
observed sum \(s\), let \([L,U]\) be the
sum of the unread intervals. Every integer
in \([s+L,s+U]\) is attainable. Assume
there is no additional later side information
at the decoder.

**Exact binary threshold.** If the correction
label is prescribed as the side of an integer
threshold \(K\), with sides \(S\le K\)
and \(S>K\), then even adaptive read ordering
has to read every nonconstant contribution
in the worst case, provided both sides are
attainable initially. To keep the label
undetermined, maintain
\[
       s+L \le K < s+U .
\]
When the controller reads a contribution
in \([a,b]\), let \([L',U']\) be
the interval from the contributions that
will still be unread. If at least one of
them is nonconstant, \(U'-L'\ge1\).
The adversary can choose an integer
\[
     x\in[a,b]\,\cap\,[K-s-U'+1,K-s-L'] .
\]
The second interval is nonempty. The
current invariant guarantees its left
endpoint is at most \(b\) and its right
endpoint is at least \(a\). The label
remains undetermined for that history.
The invariant therefore survives until
the last nonconstant read, regardless
of which legal word the controller
chooses. Reading them all is sufficient.
Correlations, a jointly observed sum or
a known exterior threshold invalidate
the stated necessity.

**Flexible reconstruction at error \(d\).**
Instead of reproducing a threshold,
allow any integer decoded output within
integer distance \(d\ge0\) of all
attainable continuations of the prefix.
The permissible centers are
\[
       [s+U-d,s+L+d]\cap\mathbb Z .
\]
With unrestricted centers, a decision
is possible if and only if
\(\sum_{i\,\mathrm{unread}}w_i\le 2d\).
In particular the ability to commit
depends on which contributions have
been read and not on their values.
An adaptive policy cannot beat the
earliest time at which some feasible
fixed observation schedule removes
width at least \(\sum_i w_i-2d\).
For a schedule reaching that bound,
select any integer center in the
interval. With equal read cost and
no constraints on read order, read
the largest widths first. With an
externally bounded correction alphabet,
the allowable center also has to be
in the prepared codebook.

**Price of a fixed observation set.**
Suppose the observed indices are
fixed, their sum ranges over
\([A,B]\cap\mathbb Z\), and the
unread width at the write is
\(W=U-L\le2d\). The exact minimum
number of decoder centers at that
write is
\[
     \left\lceil
       \frac{B-A+1}{2d-W+1}
     \right\rceil .
\]
Indeed one center can serve at
most \(2d-W+1\) consecutive
values of \(s\). Partition
the observed sums into blocks of
that size. For one block
\([s_0,s_1]\), use a center
between \(s_1+U-d\) and \(s_0+L+d\);
the interval is nonempty.
The construction and the counting
lower bound match. The decoder
must know the early cell and
observation plan for this count.
With adaptive choices visible
only to the encoder, include
the choices in the codebook
analysis.

For example with three independent
contributions in \(\{0,1,2\}\)
and tolerance one, reading two
suffices if the decoder has five
centers. Their values must be
the observed sum plus one.
All five observed sums occur
even for adaptive choice of the
two indices, since the contributions
are independent and have the same
domains. Reading all three
needs only three centers. A
fixed-width local record therefore
trades three bits after two
reads against two bits after
three. An exact nonconstant
threshold would require all
three under either read order.
This comparison holds at the
same absolute error tolerance
for the two approximate routes.

## Exact discrete recovery from overlapping interval sums

The [continuous minimax formula](#exact-minimax-loss-from-due-time-linear-summaries)
uses a convex source box. Discrete
codes can in principle make the
continuous ambiguity unattainable.
An exact extension holds for
unweighted interval sums in a
common order of the sources.

Let the independent integer
sources \(x_1,\ldots,x_n\)
range over \([a_i,b_i]\)
and let \(w_i=b_i-a_i\).
By the decision, the reader
observes exact sums on a set
of intervals \([l,r]\) of
source indices. A timely
raw coordinate is a length-one
interval. The target is
\(y=\sum_i\alpha_i x_i\)
with integer coefficients.
For two histories sharing all
observations, let \(d_i\)
be their difference. Any
integer vector satisfying
\[
  -w_i\le d_i\le w_i,\qquad
  \sum_{i=l}^{r}d_i=0
       \quad\text{on each observed interval}
\]
is attained by some such
pair. Choose their coordinates
to be \(a_i+\max(d_i,0)\)
and \(a_i+\max(-d_i,0)\).
Thus the largest diameter of
any observation fiber is
exactly the maximum of
\(\sum_i\alpha_i d_i\)
over those integer constraints.
For an unrestricted integer
reconstruction the minimum
worst absolute error is
the ceiling of half this
diameter. A midpoint of the
minimum and maximum target in
each fiber achieves it with
integer rounding, and a
maximizing pair proves
necessity.

**Exact relaxation and construction.**
Write \(p_i=\sum_{k=1}^{i}d_k\)
and set \(p_0=0\). Each
observed interval identifies
\(p_r=p_{l-1}\). Contract these
identifications and any
zero-width step. Between
neighboring prefix indices
keep the bound
\[
       |p_i-p_{i-1}|\le w_i .
\]
The contracted graph is
connected to the anchored
vertex. Its polytope of real
potentials is nonempty and
bounded. At any vertex of
the polytope the edges
whose bounds are equalities
connect every potential to
the anchor. Otherwise a
component of tight edges
could shift both up and
down by a small amount
without violating any bound,
contradicting extremality.
Along tight edges, differences
are integers. Hence every
vertex is integral, so the
linear maximization has an
attainable discrete optimizer
despite dropping integrality.
The objective on prefixes
has coefficient
\(\alpha_i-\alpha_{i+1}\)
at an interior prefix,
\(-\alpha_1\) at the initial
prefix, and \(\alpha_n\)
at the final prefix.
Sum coefficients when merging
vertices. Alternatively,
LP duality makes the optimum
a min-cost flow. Each
undirected step supplies two
arcs of cost \(w_i\) per
unit, and each vertex's net
inflow is its summed
objective coefficient.

**Zero-error test.** A constant
target on every fiber is
equivalent to zero summed
objective coefficient at
each nonanchored contracted
vertex. Sufficiency follows
from the objective above.
For necessity, set the
potential of a vertex with
nonzero coefficient to one
and all others to zero.
Every remaining positive
width is at least one, so
this is a legal integer
difference. It gives a
witness with identical
observations and different
target. The argument does
not require the same
pair to maximize every
reader's error.

For a simple case take
\(x_i\in\{0,1,2\}\) for
three sources, with target
\(x_3\). Observing
\(x_1+x_2\) alone leaves its
diameter two. Observing
\(x_1+x_2+x_3\) alone also
leaves diameter two, since
a change of two in \(x_3\)
can be exchanged with
\(x_1\). Together they
determine \(x_3\) exactly
by subtraction. Selecting
summary records by their
individual reduction in
worst error would miss
this pair. If both sums
are already available,
subtraction replaces a raw
read only when both records
reach their consumer and
the subtraction fits its
deadline. If they share
a single memory port, their
joint service must be priced.
The existing
[bank-slot test](ARCHITECTURE.md#pricing-correction-reads-against-a-fixed-deadline)
for independent word widths
does not account for that
joint information.

For arbitrary weighted
observations, the discrete
relaxation can be strict.
The observation
\(2x_1+x_2\) on
\(x_1,x_2\in\{0,1\}\)
reveals both inputs, yet
the continuous difference
\((1/2,-1)\) respects
the box and has zero
observed difference. With
target \(x_2\), the real
diameter is one and the
discrete diameter is zero.
An inexact stored sum,
dependent source codes or a
different lattice also requires
an explicit check before using
the attained bound.

## Selecting interval observations by paths between prefixes

For a target interval \([l,r]\), its
difference on two indistinguishable histories
is \(p_r-p_{l-1}\), using the
[prefix potentials](#exact-discrete-recovery-from-overlapping-interval-sums).
Make a graph with one vertex per prefix.
Each neighboring pair \((i-1,i)\) has an
uncertainty edge of length \(w_i\).
Every already visible interval sum adds a
zero-length edge between its endpoint
prefixes. The worst attainable difference
of the target is exactly the shortest-path
length between \(l-1\) and \(r\).
Each path bounds their potential difference
by its length. For attainment, take the
potential of each vertex to be its distance
from \(l-1\), shifted by the distance to
prefix zero. Distances are integer and
satisfy every edge constraint by the
triangle inequality. The discrete input
pair construction realizes the difference.

The path is also a decoder. Add or subtract
known interval sums when traversing record
edges. On uncertainty edges substitute the
midpoint of the corresponding coordinate
interval, with sign chosen by traversal.
Round the resulting target estimate to an
integer. If the path has length \(D\), the
error is at most \(\lceil D/2\rceil\).
This matches the attained lower bound for
a shortest path. An integer target and
an integer tolerance \(d\) allow precisely
the paths of length at most \(2d\).
The reconstruction uses signed linear
operations and requires access to the
records listed along the path.

**One reader and publication budget.**
Suppose every optional interval record is
individually ready and each publication
consumes one unit, with no other service
or lifetime coupling. Allow at most \(q\)
new publications. Keep layers \(0,\ldots,q\)
of the prefix graph. Existing observation
edges and uncertainty edges stay within
a layer. Traversal of an optional record
has uncertainty length zero and advances
by one layer. The least distance from the
source prefix in layer zero to any target
layer is the exact minimum possible
diameter. A feasible chosen observation
set gives a shortest simple path using
at most \(q\) of its optional edges.
Conversely a layered path identifies a
set of at most \(q\) distinct records.
Repeated traversals can be discarded,
and an unused published record cannot
improve the witness path. Integer additive
publication costs can advance by their
cost in the budget layers. This gives
a test at a stated budget rather than
assuming that individual numerical
reductions add. The deadline must
actually imply the given service budget.
A record's release, bank or reader
lifetime can impose additional constraints.

**Several readers.** A common selected
set must admit one path for every
reader at that reader's tolerance and
time. For exact targets and strictly
positive uncertainty edges, this means
connecting every required endpoint pair
with observation edges alone. With
additive publication costs and a shared
start prefix, selecting the cheapest
observations is a Steiner tree problem:
it must connect all target prefixes to
the start, can use intermediate prefixes
and pays a shared edge once. With
different endpoint pairs a forest can
serve them. Removing a paid cycle cannot
destroy connectivity. This specialization
assumes all chosen observations remain
visible to all relevant readers.
The [service example](ARCHITECTURE.md#when-two-readers-must-share-an-aggregate-route)
shows how the common route can win
against independent shortest routes in
time and still require more live records.

## Joint format selection with downstream error budgets

Use the [joint forwarding calendar](ARCHITECTURE.md#joint-selection-of-forwarding-and-write-slots)
with a fixed primary schedule and one
common deadline. Each required atomic
record \(i\) has an explicit menu of
formats and observation events. Within
this comparison every option fits the
same indivisible slot and takes the
same unit write service. Let option
\(m\) for record \(i\) admit an error
vector \(e_i\) from a compact set
\(U_{i,m}\) symmetric about zero.
The joint uncertainty is the Cartesian
product of the selected record sets.
For reader coordinate \(j\), let
\(A_{ji}\) be its exact linear map from
the error of record \(i\), composed
through the graph before taking its
absolute value. All copies of one
record share the same perturbation.
The coordinate has fixed absolute
tolerance \(\epsilon_j\).

For a fixed selection, define
\[
  \rho_{ji,m}=\max_{e\in U_{i,m}} A_{ji}e .
\]
The exact worst absolute error at reader
\(j\) in this uncertainty model is
\(\sum_i\rho_{ji,m_i}\). For the upper
bound use the triangle inequality and
symmetry. For necessity choose a
maximizing perturbation independently
for each record and align their signed
contributions to the same reader.
Different readers need not have the same
worst input. Meeting all tolerances
requires every individual bound,
because the contract covers all
admissible inputs at each reader.
When the sets are enclosures of
quantization error rather than independently
attainable sets, this becomes a sufficient
numerical guard. In that case, failure
of the guard alone is not proof of
actual loss at the network output.

**One effective tolerance.** For one
reader, give the tap arc for option \(m\)
the cost \(\rho_{ji,m}\). Keep the
port and staging constraints in the
time-expanded flow, using distinct
parallel choices for different formats
at the same tick. The minimum-cost
integral flow of full demand is the
smallest robust error achievable in
this physical model. Its path decoding
gives the jointly selected formats,
taps and writes. Infeasibility can be
numerical or physical. An exact reader
can also impose a zero budget: delete
options with any positive cost at that
reader before optimizing the other
one. More generally, suppose all
reader cost vectors for a given
record have the form
\[
       \rho_{i,m}=b_i+v q_{i,m}
\]
with the same direction \(v\ge0\)
across records and fixed baseline
vectors \(b_i\). With total baseline
\(B=\sum_i b_i\), each active reader
requires \(\sum_i q_{i,m_i}\le
(\epsilon_j-B_j)/v_j\).
If \(v_j=0\), it suffices to check
\(B_j\le\epsilon_j\). Thus the minimum
active threshold gives one equivalent
scalar constraint. This covers several
readers that differ in tolerance and
overall sensitivity but agree on the
direction of every format trade.

**Separate reader objectives can be
incompatible.** Suppose records \(x_1\)
and \(x_2\) can each supply one coarse
form at tick zero with independent
error radius one, or an exact form
at tick one. The writer and staging
can handle one word per tick and
both outputs are due after tick one.
For reader \(3x_1+x_2\) at tolerance
one, the exact slot must be used for
\(x_1\). For reader \(x_1+3x_2\) at
the same tolerance it must be used
for \(x_2\). Each is feasible alone.
Together they are infeasible on the
same service even though the exact
observations are individually offered
at the same time. A second write
without a second staging slot does
not admit both exact choices in this
calendar.

Even checking every nonnegative linear
combination of reader tolerances need
not prove a joint deterministic
solution. At one physical slot let
two alternatives have attainable
cost vectors \((0,2)\) and \((2,0)\),
with tolerance vector \((1,1)\).
They are realized, for example, by
symmetric line-segment errors along
one or the other axis, observed by the
two coordinate readers. For every
nonnegative \(\lambda\), the cheaper
option has weighted cost
\(2\min(\lambda_1,\lambda_2)
\le\lambda_1+\lambda_2\), yet neither
mode meets both original budgets.
The crossing tolerances are a real
obstruction for the two legal
integer routes. A fractional mixture
does not satisfy a per-input bound.
Thus the scalar cost is an exact tool
for the stated aligned class and a
relaxation for general competing
readers. Different physical widths,
atomic transfers, coupled rounding
errors or a nonlinear receiver may
change both the flow and the cost
formula and need their own model.

## What the Winograd inverse can infer about plane precision

The [spatial F(2,3) inverse](#combining-independent-winograd-planes-in-a-wider-k-issue)
has one column \(v_i\otimes v_j\)
for each of sixteen plane reductions.
Take one flag per plane and one
prescribed absolute radius for that
plane when flagged. A clear flag
guarantees zero error. With independent
symmetric errors, the reader bound
vector is the sum of columns
\(|v_i\otimes v_j|\) times the
flagged radii. One flag influences
every output in its column. This is
a bound on error from the declared
plane reference, including its
subsequent linear inverse and
excluding additional rounding in
that inverse.

With uniform radii the one-axis
absolute signatures are \((1,0)\),
\((1,1)\) and \((0,1)\).
They have multiplicities one,
two and one. Their outer products
give nine two-axis signatures.
Four occur once, four occur twice
and one occurs four times. Counts
within these classes are sufficient,
with a joint alphabet of
\(2^4 3^4 5=6480\) possibilities.
The [finite control](https://github.com/Vokerlee/tensor-inference-experiments/blob/76dbda0a06cd9d17a64a3e268f822326b5d431b7/reports/statistics/2026-12-21-winograd-inverse-guards/README.md)
takes all such flags and finds
only 1,140 reachable four-output
bound profiles. A fixed-width
label sufficient to reconstruct
the whole profile therefore needs
eleven bits. That is a lower
bound on a complete profile
record and a sufficient width
with an encoder and decoder.
A particular control predicate
need not retain this whole profile.
With varying radii by plane,
the absolute signatures include
those multipliers. Giving the
sixteen planes radii
\(2^{(i+j)\bmod 3}\) yields
9,304 reachable profiles and
fourteen bits in this same
comparison. Equal inverse
supports alone do not imply
equal numerical effects.

**Ordered finite decision.**
For a fixed common threshold,
terminal states need only declare
whether all four coordinates
pass. For each cut, group
reachable partial profiles
by the pair of next labels
from a clear or set next flag.
Induction shows exact equivalence
on every possible remaining
flag sequence. Thus the number
of labels is necessary and
sufficient at that cut under
the declared order and independent
flags, even with an arbitrary
deterministic update. At a
threshold of four times the
uniform error radius, row-major
order has a peak of 61 states.
Putting planes with larger
inverse support first reduces
that peak to 26 states.
These are six and five bits.
The labeled-state result does
not supply a free combinational
decoder. Whether an ordering
can be issued and which
operations or mask signals
supply the flags are separate
questions. At 128 independent
lanes and dense packing, a
complete eleven-bit profile
uses 176 B before alignment
or 192 B at 32 B allocation.
Fourteen bits use 224 B and a
sixteen-bit mask uses 256 B.
Five and six bits use 80 and
96 B before alignment but both
occupy 96 B with the same
rounding rule. One profile
stored per independently aligned
record may move no allocation
threshold at all.

**The paired observations are
a different interface.** In
a saved triple the exact forms
returned are
\(a=p_0+p_1\) and
\(b=p_3-p_1\).
The two-plane inverse construction
recovers the exact unrounded
output. If an error guard needs
odd-or-even flags from the
original planes, however, these
forms leave one free parity in
each triple. At fixed \(a,b\)
one can choose \(p_1=t\),
\(p_0=a-t\) and \(p_3=b+t\),
leaving both parity values of
\(t\) attainable. Across
five independent triples there
are 32 possibilities per
paired parity pattern. At
least one observation fiber
contains 31 distinct profiles
and some contain both passing
and failing flags at the same
threshold. Every tested fiber
can be realized with fixed
exact paired observations:
choose representatives zero
or one for the returned
parities and choose each
\(t\) from zero and one.
Thus five extra bits suffice
by returning one parity per
triple and five are necessary
for the full profile in
the worst fixed fiber.
No part of this count
makes those extra bits
observable by itself.

For a concrete numerical
contrast, suppose the reference
rounds each integer plane
separately to an even integer,
using nearest-even on a
tie, before applying the
inverse. Write \(Q\) for
that rounding rule. If
\(r=p_1\bmod 4\), translation
invariance by multiples of
four gives the two separately
rounded forms directly:
\[
  Q(a-r)+Q(r),\qquad Q(b+r)-Q(r).
\]
Two bits of phase are sufficient
for one triple. With
\(a=b=1\) and residues
zero through three, these
pairs are respectively
\((0,0),(0,2),(2,2),(2,0)\).
The two output columns
for these forms are independent.
With the other planes fixed,
the four possibilities give
distinct final outputs.
Two phase bits are thus
necessary for that isolated
triple. This lower bound does
not say that the entire tile
needs ten independent bits.
It distinguishes reconstructing
the declared separate rounding
reference from rounding a
combined output that the
hardware already has. Either
reference needs to be selected
before comparing service and
accuracy.

## One shared phase in the scaled integer F(2,3) basis

The [independent-plane phase result](#what-the-winograd-inverse-can-infer-about-plane-precision)
permits arbitrary integer reductions.
Consider instead the actual integer
operand transform from the
[paired tile construction](#combining-independent-winograd-planes-in-a-wider-k-issue),
with the integer weight transform
scaled by two on both axes and
no rounding of either transformed
operand. This gives fewer reachable
joint phases.

For one axis let \(B\) be the input
transform and \(G\) the scaled
weight transform, with rows
\((2,0,0),(1,1,1),(1,-1,1),(0,0,2)\)
for \(G\). A raw source impulse
at coordinate \(u\) and a kernel
impulse at tap \(w\) contribute the
plane vector \(B_{:,u}\odot G_{:,w}\).
Its two outer coordinates are even
and its two middle coordinates
have the same parity. The latter
holds because input rows one
and two agree modulo two, and
so do weight rows one and two.
Write \(c=(0,1,1,0)^{\mathsf T}\).
The one-axis integer generators
are therefore in the span of
\(c,2e_0,2e_2,2e_3\), with
\(e_i\) standard basis vectors.
All four generators are attainable
by signed combinations of impulses.
The impulse pairs \((1,1)\),
\((0,0)\), \((1,0)\) and
\((3,2)\) produce respectively
\(c,2e_0,c-2e_2,-2e_3\).

Expand the two-dimensional bilinear
transform as a sum over raw input
and kernel coordinates and then
over channels. Each generator
is the outer product of two
one-axis generators. Any product
of two even terms vanishes
modulo four. Thus the sixteen
integer plane reductions \(P\)
satisfy
\[
   P\equiv z c c^{\mathsf T}
           +2u c^{\mathsf T}
           +2c v^{\mathsf T}\pmod 4,
\]
where \(z=P_{11}\bmod4\), and
\(u,v\) are binary four-vectors
with \(u_1=v_1=0\).
Each of the 256 such patterns
is attainable within the raw
signed four-bit source and weight
range of the constructed case.
Indeed the three independent
entries of each binary vector
come from putting one even
axis generator against \(c\).
The center term comes from
\(c\) on both axes, with an
integer multiplier zero through
three. The
[hosted control](https://github.com/Vokerlee/tensor-inference-experiments/blob/9f12e5a1e6bb16b44c8754359d2624f3f0d543bf/reports/statistics/2026-12-21-winograd-joint-phase/README.md)
checks the 144 impulse products
and constructs all representatives
with at most nine channels,
including any two impulses
needed for \(2e_2\).

**One correction.** Consider
nearest-even rounding of each
plane to an even integer,
before the inverse. If \(z\)
is even all planes already
lie on that grid. Otherwise
only the middle two-by-two
block has a rounding error.
Set \(\eta(1)=-1,\eta(3)=1\).
The output correction to the
unrounded paired result is
\[
  \eta(z)\left(v_1^{\rm inv}
       +(-1)^{u_2}v_2^{\rm inv}\right)
      \otimes
      \left(v_1^{\rm inv}
       +(-1)^{v_2}v_2^{\rm inv}\right),
\]
where \(v_1^{\rm inv}=(1,1)\)
and \(v_2^{\rm inv}=(1,-1)\)
are the two middle inverse
columns. Each factor is twice
one coordinate vector. Thus
the correction changes at
most one spatial corner per
output lane, by four in
the scaled integer units.
After division by four this
is one underlying integer
unit. This error is sparse
per lane. It need not
occupy the same corner for
all lanes.

A tolerated receiver can use
this structure without taking
the phase bit. For a fixed
downstream linear coordinate
with coefficient \(w_{j\ell}\)
on corner \(j\) of output lane
\(\ell\), the absolute error
after division by four is
at most \(\sum_\ell\max_j
|w_{j\ell}|\). This follows
from the one-corner support
in each lane. Using independent
errors on all corners can give
a larger bound. The bound
does not assert that every
combination of lane corrections
is attainable with fixed
trained weights.

**One bit, and it is needed.**
Use the same issue forms as
the unrounded paired basis.
Let \(S_i=P_{i0}+P_{i1}\)
and \(T=P_{02}+P_{12}\).
The low bit of \(z\) comes
from \(S_1\), because
\(P_{10}\) is even. For an
odd value send its other
bit from the first half
of the \(S_1\) issue, with
\(P_{11}\) first. Then
\[
   2u_2\equiv S_2-S_1,\qquad
   2v_2\equiv T-S_0-z\pmod4.
\]
The correction corner and
sign follow. The witness
keeps weights fixed and
activates extra source
impulses only in one input.
Their plane matrices
are \(c c^{\mathsf T}\)
and
\(c(-2,3,1,2)\).
They give identical eleven
exact paired results but
separately rounded outputs
\((0,0,0,0)\) and
\((4,4,0,0)\).
The difference is supported
on the two middle rows and
has the triple null direction
\((-2,2,2)\) at horizontal
indices zero, one and three.
The hosted data provide the
five fixed filters and both
raw inputs. All arithmetic
fits signed four-bit raw
operands. Therefore some
extra information is
necessary even on physically
reachable integer-transformed
planes. One bit is sufficient
and sharp per output lane
in this reference model.
Rounding or independently
requantizing the input or
weight transforms can destroy
this reachable residue
constraint. Independent
plane tags remain the
safe interface outside it.

## The phase kernel for wider dyadic rounding steps

Take the same [scaled integer F(2,3) transform](#one-shared-phase-in-the-scaled-integer-f23-basis)
and the same eleven paired returns.
Let the separate-plane rounder have
step \(2^k\), \(k\ge1\), with
period \(2^{k+1}\) for its rounding
error. The integer lattice generated
by all raw impulse products is the
tensor product of the one-axis
lattice with basis
\(c,2e_0,2e_2,2e_3\).
An integer plane matrix in this
lattice can be written
\[
  P=zcc^{\mathsf T}+2uc^{\mathsf T}
    +2cv^{\mathsf T}+4Z ,
  \qquad u_1=v_1=0,\quad Z_{1j}=Z_{i1}=0 .
\]
Here \(z,u,v,Z\) are integer
parameters. This lattice is an
exact generation statement with
integer combinations of raw
impulses. For a finite operand
range and K extent, separate
reachability is needed for lower
bounds about actual tiles.

Let \(d=(-1,1,0,1)^{\mathsf T}\).
Two plane matrices with the same
exact paired observations differ
by
\[
    \Delta P=(t_0,t_1,t_2,t_3)^{\mathsf T}
                  d^{\mathsf T}
                +t_* d e_2^{\mathsf T}.
\]
Each \(t_i\) is the freedom in
one horizontal triple, and
\(t_*\) is the one in the
remaining vertical triple.
Intersecting with the lattice
gives exactly
\[
 t_1\in2\mathbb Z,\qquad
 t_0,t_3,t_*,t_2-t_1\in4\mathbb Z .
\]
Indeed the entries with row or
column one in the lattice form
determine \(z,u,v\). The
column-zero and column-three
conditions there require
\(t_1\) even. The outer
corner entries require
\(t_0,t_3\) divisible by four.
The remaining conditions at
column two require \(t_*\)
divisible by four and the
row-two outer-column conditions
require \(t_2-t_1\) divisible
by four. Substituting these
relations satisfies all residual
entries. Equivalently a lattice
basis for the kernel is
\(2c d^{\mathsf T}\),
\(4e_i d^{\mathsf T}\) for
\(i=0,2,3\), and
\(4d e_2^{\mathsf T}\).
Each basis vector is a tensor
product of the one-axis
generators or their integer
combinations. This supplies
a raw construction as well
as a necessary condition.

Modulo the rounding period,
this kernel has
\[
            2^{k+4(k-1)}=2^{5k-4}
\]
phase vectors for a fixed exact
observation in the unrestricted
transform lattice. In particular
there are two at step two
and 64 at step four.
Counting phases is an upper
bound on how many separate
rounded outputs are possible.
Rounded outputs can merge
phase states. The count alone
does not prove a required
side alphabet for the final
output.

**Step four is sharp.** The
[hosted finite check](https://github.com/Vokerlee/tensor-inference-experiments/blob/3709e77c4f105c6b1f4405bee976f43015e0ac5f/reports/statistics/2026-12-21-winograd-phase-step-four/README.md)
constructs all 64 kernel shifts
with raw source impulses and the
same impulse filters throughout.
It preserves a fixed-filter
witness with 53 channels, where
one tuple of eleven exact paired
returns has 64 distinct
separately rounded output tiles.
The other C128 channels can
be zero. Thus six bits are
necessary for that output
reference in the finite
constructed domain as well
as sufficient for preserving
the entire phase. The witness
does not require freely
chosen plane reductions.

For step four, send high phase
bits in the five plus returns
with widths \(1,2,1,1,1\) in
issue order. The other phase
bits follow from the observed
forms. Reuse \(S_i=P_{i0}+P_{i1}\)
and \(T=P_{02}+P_{12}\).
The phases of \(P_{01}\) and
\(P_{31}\) modulo four equal
\(S_0,S_3\) modulo four because
their paired outer products
are multiples of four.
The parity of \(P_{11}\)
equals that of \(S_1\). With
this phase reconstructed,
\(P_{21}\equiv S_2-S_1+P_{11}\)
and \(P_{12}\equiv T-S_0\)
modulo four.
The tags supply the other
one or two digits up to
modulo eight. For either
signed pair, recall its
signed middle phase \(r\)
and use \(Q(s-r)+Q(r)\)
for the rounded result
of pair sum \(s\), because
nearest-even rounding to
step four commutes with
translation by eight.

The [return headroom result](ARCHITECTURE.md#carrying-winograd-rounding-phase-in-a-result-word)
allows up to two unrestricted
tag bits per word on
the symmetric K256 envelope.
These five fields all fit.
The single tagged-return
argument for step two
does not by itself schedule
this step-four decoder.
A simple positive-only
implementation may retain
all five reconstructed
three-bit phases until
their negative returns,
up to 240 B across
128 lanes before alignment.
Deriving a tighter lifetime
or encoding the already
rounded paired form at
egress offers a different
service trade. No wider
return is required by
the conditional reference
in the checked arithmetic,
but capture and timed
decode still have to fit.

## Exact separate rounding across a K seam

Suppose a paired issue should publish
the sum of separately rounded K
segments. The
[phase-return result](#the-phase-kernel-for-wider-dyadic-rounding-steps)
keeps the original unrounded
observations and carries additional
data. Changing the published
observation allows a different trade.
Use exact signed integer arithmetic
up to each prescribed rounding,
without saturation. Let \(Q_d\)
be nearest-even rounding to
multiples of \(d=2^k\).

**Translation state.** Suppose
completed segments have rounded sum
\(A\), and the next segment adds
its unrounded value \(x\). The
physical accumulator now holds
\(S=A+x\). Its required rounded
state is \(A+Q_d(S-A)\).
With Euclidean residue
\(r=A\bmod 2d\), this is exactly
\[
                      r+Q_d(S-r).
\]
Translation by \(2d\) preserves
ties-to-even parity. Supposing
the accumulator stores \(S\)
and no other copy of \(A\) is
available, distinct residues
of \(A\) modulo \(2d\) are
distinguishable if the next
segment can range over all integer
values. Residues differing modulo
\(d\) give answers in different
output classes. Residues differing
by \(d\) give different answers
at a common halfway value of
\(S\), for \(d\ge2\).
The result therefore holds
with an exact minimum number
of labels equal to the number
of reachable prefix residues
under those continuations.
When \(d=1\) every input is
already exact and no translation
state is needed.

If \(A\) is a multiple of
\(d\), keep just
\(\alpha=(A/d)\bmod2\).
For \(S=dq+f\), \(0\le f<d\),
round up when \(f>d/2\), or
when \(f=d/2\) and
\((q\bmod2)\oplus\alpha=1\).
This is ordinary nearest
rounding except that an odd
prefix flips the tie rule.
For example at \(d=4\) and
\(S=6\), the admissible states
\((A,x)=(0,6)\) and \((4,2)\)
must return eight and four.
The bit is necessary when
both prefixes are feasible
and the segment can reach
a tie. The same one-bit
rule works across multiple
segments on nonincreasing
dyadic steps, since earlier
rounded steps are multiples
of the current one. More
generally a guaranteed prefix
lattice \(2^h\mathbb Z\) needs
at most \(\max(0,k+1-h)\)
bits, and exactly that
under full reachable residues
and unrestricted next segments.
Changing segment order
can reduce state, but it
can also change physical
operand readiness.

**Exact fallback.** If the
first raw segment \(p\) is
replaced by \(A=Q_d(p)\),
a later request for the
unrounded paired sum needs
\(\delta=p-A\) since it must
return \(S+\delta\).
For an even rounded quotient,
one cell contains \(d+1\)
integers including both
ties. They all give the same
\(A\) and the same \(S\)
under a common next segment.
A late raw fallback can
therefore need \(k+1\)
bits, even if the rounded
path needs only one.
The sum of independent
field widths is not a
necessary joint cost.
The residue \(p\bmod2d\)
determines both \(\alpha\)
and \(\delta\); its
\(2d\) values correspond
bijectively to the
\(d+1\) even-cell and
\(d-1\) odd-cell cases.
It gives exactly \(k+1\)
fixed-width bits in the
unrestricted late-choice
model. A support restricted
by the source transform
or a reader that only
requires a quotient of
the raw result may need
fewer.

**Keep the seam exact
and round at egress.**
There is also a way to
emit the separately rounded
sum without feedback into
the next MAC. Keep the
first raw segment's
residue modulo \(2d\)
until the unrounded
pair sum returns. Let
\(q\) and \(f\) be the
quotient and remainder
of that sum, and let
\(q_1\bmod2,f_1\) be
the first segment's
quotient parity and
remainder. The other
remainder is
\(f_2=(f-f_1)\bmod d\)
and the borrow is
\(\beta=[f<f_1]\).
Its quotient parity is
\((q-q_1-\beta)\bmod2\).
If \(u_1,u_2\) are their
two nearest-even round-up
decisions, publish
\[
                    d(q-\beta+u_1+u_2).
\]
The correction to \(q\)
is only minus one, zero
or one. If there is no
borrow, the two remainders
sum to less than \(d\)
and cannot both round up.
With a borrow the sum
of the two increments
minus one is already
in that range. The
expression avoids
reconstructing the full
individual sums.

The [arithmetic check](https://github.com/Vokerlee/tensor-inference-experiments/blob/3002631fdbf9d0f57a280fb6f24304aec25f704c/reports/statistics/2026-12-21-winograd-rounding-seam/README.md)
compares both placements
with direct separate
rounding. It covers
8,214 signed pairs,
85,184 mixed-step triples
and twenty constructed
tile scenarios, including
a mixed ordering of steps.
It checks values, not the
cost of feedback or egress
units. The egress variant
still needs the full local
phase or an equivalent
structured observation,
even when it exports no
phase field.

## Which early projections survive a late vector gate

Let \(u\) be an early activation vector, \(g\) a later gate vector,
and \(W\) a fixed linear projection. Keep the receiver
\(y=W\operatorname{diag}(g)u\) exact for this first analysis.
The encoder knows \(u\) before the gate arrives, and the decoder
later gets \(g\) and any already retained linear observations
\(Pu\). There is no replay of discarded coordinates. Let
\(\mathcal G\) be the admitted set of gates. Assume each member
can follow every compared history. A graph may correlate its two
branches; using their Cartesian product then establishes safety on
a larger domain and does not prove a lower bound for that graph.

For a proposed linear record \(Eu\), the necessary and sufficient
condition on a full-dimensional exact real domain is
\[
  \operatorname{row}(W\operatorname{diag}(g))
  \subseteq \operatorname{row}[P;E]
  \qquad \text{for every }g\in\mathcal G .
\]
For sufficiency, express the required rows as combinations of
known rows after the decoder learns the gate. For necessity, a
direction in \(\ker[P;E]\) on which any required row is nonzero
gives two nearby admissible histories with the same observations
and different outputs for the same gate. Over the full vector
space of a finite field the same proof uses a nonzero direction
directly. On a restricted finite domain use actual reachable
collisions instead of assuming every kernel direction is reachable.

Let \(S\) be the span of the required rows over all gates.
The smallest number of additional linear coordinates is
\[
  \dim(S+\operatorname{row}P)-\operatorname{rank}P .
\]
Store a basis of the missing rows modulo \(\operatorname{row}P\).
To compute the span, it suffices to stack the matrices
\(W\operatorname{diag}(g)\) over a basis of the gate span.
If gate restrictions leave only an affine reference \(g_0\) and
allowed individual coordinate increments, each permitted increment
supplies a difference of two gated projections. Whenever
\(W_{:,i}\ne0\), an independent increment at coordinate \(i\)
forces its unit row into \(S\). Thus even a one-row projection can
require one separately distinguishable coordinate for every active
input. For one common scale on a group \(I\), the required rows
on that group are instead those of \(W_{:,I}\), provided that
the group scales span independent choices across the partition.
The additional dimensions are charged after accounting for
\(P\). If the domain is finite, an arbitrary record must separate
the different receiver signatures within each observed fiber. An
achievable linear dimension does not specify the number of bits for
a bounded real-valued code or the physical cost of forming it.

### A rounded gate can invalidate the common-scale shortcut

For a fixed receiver that rounds each gated coordinate before the
matrix reduction, replace its row-span check by constancy of
\[
            W Q\bigl(\operatorname{diag}(g)u\bigr)
\]
on each fiber of the proposed record and side observations. Here
\(Q\) is the original elementwise rounding operation. The condition
over fibers is necessary and sufficient for exact recovery from those
observations under the same admitted continuations. It does not
grant a cheap decoder.

For BF16 with nearest-even rounding, let \(h=2^{-7}\), \(x_k=1+kh\), and take
\(W=(1,-1)\). The early pairs \((x_0,x_1)\) and \((x_1,x_2)\)
have the same projected value \(-h\). With the same common gate
\(g=3/2\), their products before rounding in units of \(h\) are
\((192,193.5)\) and \((193.5,195)\). On this binade BF16 rounds
193.5 to 194. The actual projected results are consequently
\(-2h\) and \(-h\). Each is also exactly representable if the
projected result is subsequently written to BF16. Giving a decoder
only the common gate and the early projected value precludes
absolute error strictly below \(h/2\) on both inputs. This is a
reachable collision of individual representable operands, without
overflow or approximate evaluation of the counterexample.

The successful exact common-scale rearrangement consequently needs
a matched placement of conversions, a certificate that the
products are exact, or a separately retained correction. Restricting
the admissible gate family alone does not certify the transform.
This is the same distinction between composing linear return forms
and [preserving their original rounding points](#exact-separate-rounding-across-a-k-seam),
now across a nonlinear vector stage before the next matrix reader.

## The smallest worst-case error of an early gate record

Use the [late-gate receiver](#which-early-projections-survive-a-late-vector-gate)
in exact arithmetic. The early vector \(u\) belongs to a centrally
symmetric convex set \(X\), centered at zero. The decoder sees the
retained linear observation \(Au\) and the eventual gate \(g\).
The set \(G\) of admitted gates is common to all histories.
For positive output tolerances \(\epsilon_j\), measure error by
\(\|z\|_{\epsilon}=\max_j |z_j|/\epsilon_j\).
For bounded output ranges, the smallest worst-case error over
arbitrary decoders is
\[
  R(A)=\sup_{v\in X\cap\ker A,\ g\in G}
           \|W\operatorname{diag}(g)v\|_{\epsilon}.
\]
This expression is exact. The two histories \(v,-v\)
have the same retained observation zero. A decoder exposed to the
same gate must incur at least half the distance between their
outputs on one of them. Conversely, for a fixed observation and
gate, take the midpoint of the infimum and supremum for each
output coordinate separately. For any two histories \(u,u'\) in
the same fiber, \((u-u')/2\) lies in \(X\cap\ker A\).
The coordinate ranges are at most twice the claimed radius.
The midpoints therefore attain the bound. The derivation uses
coordinatewise output tolerances and does not provide a cheap
midpoint decoder for general \(W\). For a nonsymmetric finite
domain the fiber-radius characterization still holds, but its
kernel simplification requires the stated domain symmetry and
midpoint condition.

Suppose \(G=\{c+e:|e_i|\le\delta_i\}\), the deviations are
independently reachable, and the centered map
\(W\operatorname{diag}(c)u\) is recoverable from \(Au\).
In a lost direction the centered contribution is zero. For any
output row, choose each deviation sign to align its error term.
The exact radius becomes
\[
 R(A)=\sup_{v\in X\cap\ker A}
          \max_j \frac{\sum_i |W_{ji}v_i|\delta_i}{\epsilon_j}.
\]
If the decoder observes only the common center rather than
the full gate, independent deviations must instead remain in the
output range at that observation. For a known \(u\), the centered
prediction then has exact worst-case output error
\(\max_j \sum_i |W_{ji}u_i|\delta_i/\epsilon_j\).
This quantity also certifies that decoder when it elects to ignore
the residual deviations after computing the center output.

For a cheap sufficient test, let
\(a_i=\max_j |W_{ji}|/\epsilon_j\) be fixed by the receiver and
its tolerance. Accumulate \(\sum_i a_i|u_i|\delta_i\) as the
early data are seen. This needs one scalar absolute-weighted
reduction, with fixed interval radii and weights eligible for
precomputation. A fallback can retain selected lanes and later
use their actual gates. Omit those lanes from the bound and
charge every live retained value. With multiple receivers,
one scalar maximum across rows may be loose. For \(W=I_n\)
and all \(|u_i|\delta_i/\epsilon_i=1\), the bound returns \(n\)
where the exact center error is one. One accumulator per fixed
group of rows interpolates between these costs but still ignores
the kernel when its certificate only sums absolute contributions.

### One projection row reduces the decoder to a weighted median

Let \(W=w^{\mathsf{T}}\), \(|u_i|\le b_i\), and retain
\(s=\sum_i w_i u_i\) and any chosen coordinates of \(u\).
Remove the retained contributions from \(s\), and write
\(B_i=|w_i|b_i\) for each remaining coordinate. After observing
\(g\), take a weighted median \(m\) of the remaining gate
coordinates with weights \(B_i\). Use \(m\) times the remaining
sum, plus exact contributions from the retained coordinates.
For that gate the worst absolute error is exactly
\[
  \min_m \sum_{i\,\mathrm{remaining}} B_i |g_i-m| .
\]
The upper bound follows by subtracting \(m\) from the gates.
For the matching lower bound let \(z_i=w_i v_i\) in the
zero-observation fiber. It ranges over \([-B_i,B_i]\) with
\(\sum_i z_i=0\). Set \(z_i=B_i\) for \(g_i>m\),
\(z_i=-B_i\) for \(g_i<m\), and balance the total using
the remaining intervals at \(g_i=m\). The weighted median
property makes this balance possible and the attained value is
the stated bound. With zero total weight the row contribution
vanishes; any choice of \(m\) works.

For \(k\) equal weights \(B\) and a common interval
\([c-\delta,c+\delta]\), the worst radius over all gates is
\(2B\delta\lfloor k/2\rfloor\). Pair the sorted lower half with
the upper half in the sum of absolute deviations from a median.
Each pair contributes at most \(2\delta\), attained by putting
the lower and upper groups at opposite endpoints. At most one
unretained nonzero-weight term is recovered exactly from the
existing sum. The scalar center bound \(kB\delta\) is tight
for even \(k\), and can overcharge one term for odd \(k\).
Applying a different median to each dense output row may cost
more than the saved writes. This result gives an exact decoder
for a single row or proportional rows, conditional on the gate
being observable before those outputs are due.

For a matched rounded reference, suppose each gated coordinate
differs from its ideal product by at most \(\eta_i\) uniformly
over the admitted histories, with subsequent projection exact.
The normalized projection error from that rounding is at most
\(\rho=\max_j\sum_i |W_{ji}|\eta_i/\epsilon_j\).
By triangle inequalities the rounded receiver radius lies between
\(\max(0,R(A)-\rho)\) and \(R(A)+\rho\) over the same domain.
A discrete representable input domain can use the general fiber
test or an explicit pair of reachable histories for a lower
bound. Add subsequent arithmetic and output conversion error
separately. A runtime interval derived after the original values
are discarded cannot authorize a raw fallback that still needs
them.

## Moving a common accumulator scale to the output

Suppose a certified route starts a late matrix reduction with
\(\alpha p\) and then accumulates the ordinary late products
\(a_i b_i\) to produce \(\alpha p+\sum_i a_i b_i\).
Here \(\alpha\) is a nonzero common scale for the output row.
The inputs \(a_i,b_i\) are the values after the original operand
conversions. If the interface can supply
\(a'_i=a_i/\alpha\) exactly before each late issue, an alternative
keeps the normal preload \(p\), computes
\(p+\sum_i a'_i b_i\), and scales only the result by \(\alpha\).
It uses the original number of mathematical products, and can
use the original issue count if the rescaled operands can keep
the same K partition. The original points of conversion for the
gate product are not moved by this identity.

For \(\alpha=\pm2^m\), the relocation can also preserve the
reference fused multiply-add sequence in a binary nearest-even
accumulator. Assume exact conversion of \(\alpha p\), of every
\(a'_i\) in the operand format, and of the final result's
scale back. Assume every nonzero intermediate and its scaled
counterpart lie in the ordinary normal ranges, away from
overflow and any underflow boundary where scaling could change
the set of nearest representable values. Under those conditions,
nearest-even rounding commutes with the common scale.
Scaling by a power of two preserves significands and their tie
parity, and nearest-even is sign symmetric. The exact pre-round
sum in the alternative is the corresponding reference sum
divided by \(\alpha\), inductively starting at \(p\). Hence
every rounded accumulator has the same relation and the final
scale recovers the reference before publication. For a different
sequence such as separately rounded multiply followed by add,
the same reasoning requires the relation at every intermediate
rounding point.

Exact operand representability matters even when the final
answer fits. Use BF16 operands and an exact FP32 accumulator
for one product with \(p=0\), \(a=2^{-126}\), \(b=1\),
and \(\alpha=2^9\). The ordinary reference returns
\(2^{-126}\). The new operand would be \(2^{-135}\), below
half the smallest positive BF16 subnormal \(2^{-133}\).
Nearest-even turns it into zero, and output scaling cannot
recover the reference. An integer operand can fail the test
without a range edge: dividing an odd integer code by two
cannot be represented on the same integer grid.

If an arbitrary scale is replaced by a signed power of two,
charge that approximation before doing a bitwise transform
comparison. For a fixed early projection \(p\) and the
[coordinatewise receiver tolerance](#the-smallest-worst-case-error-of-an-early-gate-record),
the added normalized error in exact arithmetic is
\[
              |\alpha-\widehat\alpha|\,\|p\|_\epsilon .
\]
Between two consecutive allowed positive powers of two the
nearest of the two has worst relative scalar error \(1/3\),
attained at their arithmetic midpoint. The corresponding
negative interval is symmetric. Range saturation of the
allowed exponents and any physical rounding error are separate.
A dyadic-only interface therefore covers a certified domain,
with ordinary scaling or an exact fallback needed on excluded
cases.

## Certifying a packet mask before selecting the scale

Consider a fixed matrix receiver \(Wx\) with allowed absolute
errors \(\epsilon_j\) at its outputs. Let \(S\) be the
union of packets proposed for omission and \(R\) the retained
coordinates. Use the
[numeric zero rule](FORMAT.md#when-rounding-creates-an-empty-matrix-packet)
for symmetric nearest-even quantization of the retained values.
For an admissible dyadic scale \(s\), the exact signed error
from omission alone in output row \(j\) is
\(-\sum_{i\in S}W_{ji}x_i\). Let \(b_j\) be its absolute
value or a certified upper bound. With exact projection and
independent rounding-residual intervals \([-s/2,s/2]\)
on retained coordinates, a sufficient receiver test is
\[
       b_j+\frac{s}{2}\sum_{i\in R}|W_{ji}|\le\epsilon_j
       \quad \text{for every }j .
\]
If \(b_j\) is exact, the bound is sharp for that relaxed box:
one can choose residual signs to reinforce the dropped
contribution in the tested output row. Actual nearest-even
errors need not realize that sign pattern. Subsequent
rounding and other graph operations need their own error
propagation before using an end-to-end budget. Offline weight
sums and cheap observed activation magnitudes can bound
\(b_j\), or make a more conservative shared-row test.
Computing the exact omitted matrix contribution solely to
decide whether to omit it would have to be charged.

With an unmasked common scale, a design that forces zero
codes on \(S\) while covering all input values must have
\(s\ge \max(M_{S\cup R}/Q,2M_S)\), where \(M_U\)
denotes the maximum magnitude on set \(U\). With an explicit
mask before scale selection, rounding only the retained values
requires \(s\ge M_R/Q\). The upper bound from the receiver
test is the same in both cases. In this conservative model,
the cheapest scale choice is therefore the smallest supported
dyadic step meeting the corresponding lower bound and all
upper bounds. A row with no retained weight only requires
\(b_j\le\epsilon_j\). Scale floors, packet metadata, the
cost of the mask, and raw fallback remain separate
requirements. Choosing finer precision after the same mask
weakly improves this **certificate** and need not monotonically
improve the realized error when cancellation changes.

An exact small witness separates the two choices for a
specific receiver. Let the omitted packet contain \((1,1)\)
and the retained packet \((4,3)\), with \(Q=7\) and
\(W=(-1/4,-1/4,0,1)\). Zero padding embeds each packet in
any larger packet width. The reference gives \(5/2\).
The finest common step that makes the omitted packet zero
is two. The retained pair rounds to \((4,4)\), and the
output error is \(3/2\). A still coarser dyadic step either
produces the same retained value four at step four, or rounds
three to zero at steps eight and above. Masking the first
packet before scale selection admits step one and gives error
\(1/2\). For a tolerance of one, the explicit mask is valid
and every implicit common-scale alternative that skips the
same packet fails in this fixture. The example uses finite
exactly representable values. It does not claim that deciding
the mask is free or that all masks improve a real receiver.

## Exact relative error test from a joint source Gram matrix

At a linear receiver compare the activation \(x\) and the
candidate \(x+e\), where \(e\) is the realized source
quantization residual. With \(H=W^{\mathsf T}W\) and
relative tolerance \(\epsilon\), acceptance means
\[
              e^{\mathsf T}He-\epsilon^2 x^{\mathsf T}Hx\le0 .
\]
The inequality remains defined at a zero reference output and
then requires zero output error. It accounts for the linear
receiver only. Finite accumulator changes, other nonlinear
readers and final rounding need their own error terms or a
different matched test.

Suppose the observer knows only the source Gram entries
\(X=\|x\|^2\), \(E=\|e\|^2\), \(J=x^{\mathsf T}e\).
Do not assume it knows their orientation relative to \(W\).
Let \(\lambda_+\) and \(\lambda_-\) denote the largest
and smallest eigenvalues of \(H\). Set
\[
             T=E-\epsilon^2 X,\qquad
             D=\epsilon^2(XE-J^2).
\]
The matrix \(ee^{\mathsf T}-\epsilon^2xx^{\mathsf T}\)
has at most one positive and one negative eigenvalue. Including
zeros when the rank is below two, the signed pair is
\[
               \mu_\pm=\frac{T\pm\sqrt{T^2+4D}}2.
\]
For independent \(x,e\), the determinant on their span is
\(-D\) and its trace is \(T\). For a collinear or zero pair,
the formula gives the one nonzero eigenvalue and zero if
needed. The exact maximum of the relative error test over all
orientations with the known Gram matrix is
\[
                   R=\lambda_+\mu_+ + \lambda_-\mu_- .
\]
Indeed, in an orthonormal eigenbasis of the rank-two test
matrix, its positive direction contributes at most
\(\lambda_+\mu_+\) and its negative direction at most
\(\lambda_-\mu_-\) by the Rayleigh bounds. A common rotation
of \(x,e\) preserves their Gram entries and can map those
directions onto the two extremal eigendirections of \(H\).
In the rank-one case only the relevant extremal direction is
needed. This is sharp for the orientation relaxation. The
actual quantizer or graph can restrict orientations; a
worst-case negative claim on that graph needs a reachable
witness or a justified relaxed-domain claim.

Using \(J\) never weakens the corresponding bound with the
two norms alone under the same relaxation. Dropping \(J\)
allows the zero-correlation extremum, reducing to the separate
spectral envelope \(\lambda_+E-\epsilon^2\lambda_-X\)
when two independent source directions are available. For a
rank-deficient nonzero receiver, \(\lambda_-=0\) and
\(R=\lambda_+\mu_+\). For positive \(\epsilon\) and a
noncollinear pair, \(XE-J^2>0\), so \(\mu_+>0\).
Thus no orientation-invariant function of these three moments
alone certifies this pair in the relaxed model. A collinear
pair passes when \(T\le0\). If the observer already computes
the two norms of \(x\) and \(x+e\) and the residual norm,
the cross term follows from
\(2J=\|x+e\|^2-X-E\), with the corresponding finite
accumulation error accounted for.

There is also a finite ambiguity under an actual quantizer.
Take \(W=(1,0)\) and the two inputs
\((1,1/256)\) and \((1/256,1)\). The finest covering
dyadic INT8 step is \(1/64\) for both. Rounding retains the
unit coordinate and turns the smaller one into zero, so the
two source–residual pairs are coordinate permutations with
identical Gram entries. Output relative errors are zero and
one respectively. Both reference outputs are nonzero and
all operands are exactly representable. Any tolerance strictly
between zero and one requires distinguishing these two inputs.

### Directional observations and affine receivers

For an affine receiver \(Wx+b\), decompose
\(b=Wz+b_\perp\) with \(b_\perp\) orthogonal to the range
of \(W\). All quantities in this decomposition can be computed
from the fixed receiver. Apply the test to \(x+z,e\) and add
\(-\epsilon^2\|b_\perp\|^2\) to the result. Computing the
shifted Gram matrix from the unshifted one requires the two
additional scalar projections on \(z\) as well as fixed
constants. Bias therefore cannot be assumed free in the
runtime observation unless an existing path already supplies
those values.

One can also observe the coordinates of both vectors on a
fixed invariant subspace of \(H\), for example selected
right singular directions of \(W\). Evaluate their contribution
\(C_0\) exactly and subtract their Gram entries from the
whole-source entries. Compute \(R\) on the orthogonal
complement using its own spectral extrema. Orthogonality in
both source and receiver quadratic form yields an exact
orientation-relaxed test \(C_0+R\le0\), including the bias
constant in \(C_0\) if present. An arbitrary observing
subspace can have cross terms with its complement; omitting
them is unsafe. The complement can be zero-dimensional,
in which case only the observed contribution remains.

The hot test can avoid a square root. With certified spectral
bounds \(A\ge\lambda_+\) and \(0\le B\le\lambda_-\),
compute \(L=-2C_0-(A+B)T\) and accept if
\[
          L\ge0,qquad
          L^2\ge(A-B)^2(T^2+4D).
\]
For exact extrema and exact Gram entries this is equivalent
to the orientation-relaxed test. Spectral enclosures yield
a sufficient test and do not weaken safety. Exact wide
integer arithmetic or certified outward arithmetic still has
to justify the comparisons and their product widths.

## Accounting for cross terms of an observed source subspace

Extend the [joint Gram test](#exact-relative-error-test-from-a-joint-source-gram-matrix)
to an arbitrary observed subspace with an orthonormal
basis \(U\). Use \(V\) for an orthonormal basis of its
complement in the derivation. No explicit complement basis
is required by the implementation. Write
\(x=Uu+Vy_x\), \(e=Uv+Vy_e\), and let
\(Y=[y_x, y_e]\). The observer knows \(u,v\) and the residual
two-by-two Gram matrix \(G=Y^{\mathsf T}Y\), obtained by
subtracting the observed coordinates' Gram contribution.
Let \(H=W^{\mathsf T}W\) and \(J=\operatorname{diag}(-\epsilon^2,1)\).
For the affine receiver \(Wx+b\), define
\[
\begin{aligned}
 C_0 &= \|WUv\|^2-\epsilon^2\|WUu+b\|^2,\\
 H_R &= V^{\mathsf T}HV,\quad
 B=V^{\mathsf T}HU,\quad d=V^{\mathsf T}W^{\mathsf T}b,\\
 C &= [\,-\epsilon^2(Bu+d),\ Bv\,].
\end{aligned}
\]
The signed relative error test on a completion is exactly
\[
       C_0+\operatorname{tr}(H_R YJY^{\mathsf T})
           +2\operatorname{tr}(C^{\mathsf T}Y).
\]
This handles a fixed bias directly. In this form there is no
need to find a source vector whose projection equals the
bias, or to observe source projections on that vector.

The quadratic part has maximum \(q_+\) and minimum \(q_-\)
over the common Gram fiber from the two-extremes proof.
For eigenvalues \(\mu_+\ge0\ge\mu_-\) of \(YJY^{\mathsf T}\),
take \(q_+=\lambda_{\max}\mu_++\lambda_{\min}\mu_-\)
and \(q_-=\lambda_{\min}\mu_++\lambda_{\max}\mu_-\),
with the extrema of \(H_R\). The exact one-sided support of
the **linear** cross term on that same fiber is
\[
    2 S=2\|C G^{1/2}\|_*=
    2\sqrt{\operatorname{tr}(C^{\mathsf T}C G)
                       +2\sqrt{\det(C^{\mathsf T}C)\det G}} .
\]
Here \(\|\cdot\|_*\) is the sum of singular values.
To prove the first equality, write \(Y=QG^{1/2}\) where
\(Q\) is isometric on the support of \(G\). Choose its
images to match the singular directions of
\(C G^{1/2}\). Each corresponding inner product is at most
one, and all can attain one simultaneously. The same proof
works when the support has rank zero or one. The second
formula uses the trace and determinant of the two squared
singular values. For example, if the two residual columns
coincide and the two linear coefficient columns oppose exactly,
this cross contribution vanishes. Adding independently
maximized cross terms can miss that cancellation.

Writing \(M\) for the true maximum of the complete test on
the fiber, we get
\[
  C_0+\max(q_+,q_-+2S)\le M\le C_0+q_++2S .
\]
For the lower bound from \(q_+\), take a quadratic maximizer
and choose its sign to make the cross term nonnegative. For
the other lower bound, take a linear maximizer. The upper
bound sums their possibly different maximizers. Its gap
above the lower bound is at most
\(\min(2S,q_+-q_-)\). Accept if the upper bound is at most
zero. A positive lower bound excludes a guarantee over the
whole orientation fiber, conditional on that fiber being the
declared uncertainty set. It does not by itself prove a
reachable violation under a particular quantizer.
The bounds meet when \(C=0\), when the complement is
one-dimensional or isotropic, and in any case where the
quadratic part is constant over the fiber.

All small matrices required for \(C^{\mathsf T}C\) follow
from the statically prepared \(B^{\mathsf T}B\),
\(B^{\mathsf T}d\) and \(d^{\mathsf T}d\).
The runtime values are \(u,v,G\). This requires small
quadratic forms in the number of observed coordinates,
independent of the dimensionality of the unobserved vector.
A reduction with \(k\) observed coordinates still needs its
\(k\) projections on each source, or already available
equivalents. Approximate statistics or a dynamic bias need
additional enclosures. A cheap conservative variant replaces
\(S\) by \(\sqrt{2\operatorname{tr}(C^{\mathsf T}C G)}\)
when avoiding the determinant calculation is worth the
looser bound.

### A finite false acceptance when the cross term is dropped

Take \(W=(1,128)\), observe the first source coordinate, and
use inputs \((1,1/256)\) and \((1,-1/256)\). The finest
covering INT8 step is again \(1/64\), so the second coordinate
rounds to zero in both cases. Both inputs produce the same
observed coordinates of \(x,e\) and the same residual Gram
matrix. Their reference outputs are \(3/2\) and \(1/2\),
and the candidate output is one. At tolerance \(1/2\),
the first relative error is admissible and the second is
not. If the two cross terms are dropped, the squared test
for both histories is \(-1/16\), which would accept them.
With the terms present, the two squared tests are
\(-5/16\) and \(3/16\). The one-dimensional complement
makes the cross-support bound exact on this finite pair.

## Best common observation dimension for relative accuracy

The [Gram certificate](#exact-relative-error-test-from-a-joint-source-gram-matrix)
calculates the worst orientation relative to an unseen
receiver. To compare all linear observers of a given rank,
consider the fiber in which both the activation \(x\) and
its residual \(e\) have zero observed coordinates. An
observer of rank \(r\) uses the same fixed map for both,
so those vectors lie in a chosen unseen subspace \(S\)
of dimension \(d=n-r\). Assume a linear receiver, a feasible
pair Gram matrix of rank at most \(d\), and the full
orientation relaxation within that subspace. This is a
necessary fiber to handle for a guarantee that covers all
admitted observations, provided the actual domain includes
the relevant zero-observation orientations. It is not a
claim that every nonzero-observation fiber behaves the same.

Write the eigenvalues of \(H=W^{\mathsf T}W\) in
ascending order \(\lambda_1,\ldots,\lambda_n\).
For the signed Gram eigenvalues \(\mu_+\ge0\ge\mu_-\),
the worst relative test on \(S\) is
\[
  \mu_+\lambda_{\max}(H|_S)
     +\mu_-\lambda_{\min}(H|_S),
\]
where \(H|_S\) denotes its orthogonal compression to \(S\).
Let \(L=\lambda_{r+1}\), \(U=\lambda_d\), and
\(T=\mu_++\mu_-\). The smallest attainable worst test is
\[
 \begin{cases}
    \mu_+ U+\mu_- L, & L\le U,\\
    T U, & L>U\text{ and }T\ge0,\\
    T L, & L>U\text{ and }T<0.
 \end{cases}
\]
A rank equal to the full input dimension leaves no unseen
nonzero pair and instead uses the observed linear response.

The compression constraints themselves are classical
[interlacing](../../literature/papers/1957-fan-pall-hermitian-compression.md).
An elementary extreme-value construction suffices here.
A \(d\)-dimensional subspace intersects the span of the
largest \(n-d+1\) eigenvectors and the span of the
smallest \(n-d+1\) eigenvectors. Its compressed maximum
is therefore at least \(U\), and its minimum at most
\(L\). If \(L\le U\), keep the middle eigenvectors with
indices \(r+1\) through \(d\). Pair each of the \(r\)
lower directions with one of the \(r\) upper directions.
For each pair choose a unit linear combination with
Rayleigh quotient in \([L,U]\). The combinations are
orthogonal and have zero mutual \(H\)-inner products
because their spectral supports are disjoint. The result
has the required dimension and both compressed extrema
are attained. This construction applies directly when
\(r+1\le d\); if the spectral limits coincide across a
larger overlap, use the scalar construction below.

If \(U\le L\), fix \(\theta\in[U,L]\). At least
\(d\) eigenvalues are no greater than \(\theta\) and
at least \(d\) no smaller. Use existing \(\theta\)
directions when available, and construct any remaining
directions by pairing an unused strictly lower and
strictly higher eigenvector and mixing to Rayleigh quotient
\(\theta\). This produces a scalar compression
\(\theta I_d\). When \(T\ge0\), the objective is at
least \(T\lambda_{\max}(H|_S)\ge TU\).
When \(T<0\), it is at least
\(T\lambda_{\min}(H|_S)\ge TL\).
The scalar compression attains these bounds at the
corresponding endpoints. The proofs also cover repeated
eigenvalues and rank-one feasible Gram matrices.

### Relative and absolute observations can prefer different directions

For spectrum \((0,9,25)\), observe one coordinate and leave
two unseen. Observing the strongest eigenvector leaves
compressed spectrum \((0,9)\). Any feasible noncollinear
pair at a positive tolerance has \(\mu_+>0\), and this
observation gives a worst test of \(9\mu_+>0\).
Another observation leaves the middle eigenvector and
\((4e_1+3e_3)/5\) unseen. Both have quotient 9 and are
orthogonal in the compression. Its worst test is \(9T\),
passing whenever \(T\le0\). For instance \(X=1\),
\(E=1/16\), \(J=0\), and \(\epsilon=1/2\) distinguish
these two observation designs. The second design lifts the
worst reference direction without increasing the largest
error gain in the unseen part.

If a lower reference magnitude is already proved by a
different observation, and only the residual is uncertain
with zero observed coordinates, the absolute residual
energy worst case is \(E\lambda_{\max}(H|_S)\).
Its optimum is \(E\lambda_d\), realized by observing the
top \(r\) directions. Thus the preferred observation
generally depends on whether the denominator also needs
certification. The comparison grants arbitrary exact linear
directions. Quantized coefficients, restricted wiring and
unequal observation maps on activation and residual require
separate analysis.

## Deferring block scales through normalization moments

The [common-scale identity](#when-a-downstream-normalizer-erases-the-activation-scale)
can extend to different block scales without first materializing
a widened input vector. Let \(q_i\) be signed integer codes,
\(x_i=s_0 2^{h_g}q_i\) in block \(g\), and choose \(s_0>0\)
as the minimum dyadic scale in the normalization group.
Then \(h_g\) is a nonnegative integer. Use
\[
 S_g=\sum_{i\in g}q_i,\quad Q_g=\sum_{i\in g}q_i^2,\quad
 S=\sum_g2^{h_g}S_g,\quad Q=\sum_g2^{2h_g}Q_g .
\]
Only block summaries need alignment while collecting moments.
With \(n\) lanes in the normalization group, put
\(u_i=2^{h_g}q_i\) and \(\epsilon'=\epsilon/s_0^2\).
The exact pre-affine outputs are
\[
 \operatorname{RMSNorm}:\quad
       \frac{u_i}{\sqrt{Q/n+\epsilon'}},
 \qquad
 \operatorname{LayerNorm}:\quad
       \frac{nu_i-S}{\sqrt{nQ-S^2+n^2\epsilon'}} .
\]
These formulas preserve the original represented real values.
The output stage can apply the factor to each block's codes and
a shared offset for LayerNorm, holding the narrow codes until
that stage. Different relative block scales remain necessary,
either in their metadata or an equivalent record: changing one
block alone changes the direction that the normalized result
observes. Integer-only square root and dyadic alignment
before LayerNorm already have published controls in
[I-BERT](../../literature/papers/2021-kim-ibert.md) and
[FQ-ViT](../../literature/papers/2022-lin-fq-vit.md).
The comparison here moves alignment out of the per-lane
statistics path, where block sizes, exponent spread and
retention determine its service.

For \(n=4096\), signed codes of magnitude at most 127,
block size 32 and exponent spread at most eight, the local
sum of squares fits 19 unsigned bits. The aligned \(S\)
fits 28 signed bits, \(Q\) fits 42 unsigned bits, and both
\(nQ\) and \(S^2\) fit 54 unsigned bits before the
LayerNorm subtraction. The centered numerator fits 29
signed bits from
\(|nu_i-S|\le2(n-1)127\cdot2^8\).
These are widths for exact integer accumulation.
The regularizer, reciprocal square root, affine gains and
publication conversions still have separate representations.
Comparison with a rounded dequantization path requires proof
that the reassociation preserves its results or consumes an
explicit part of the end-to-end allowance.

### Separate allowances for mean and variance

Suppose only the normalizer's statistics are approximated,
not the numerator input values. Let \(\mu,V\) be the true
mean and centered variance in physical coordinates, with
\(V>0\). Let \(\widehat\mu,\widehat V\) be the
candidate and set \(A=V+\epsilon\),
\(B=\widehat V+\epsilon>0\). Before lane gains and bias,
the exact relative squared L2 error is
\[
 \left(\sqrt{A/B}-1\right)^2
    + \frac{A(\widehat\mu-\mu)^2}{VB}.
\]
Subtract the two normalized outputs. The centered true
input and the constant mean-error vector are orthogonal,
so their squared contributions cannot cancel. For RMSNorm
use the uncentered mean square and zero mean difference.
If \(V=0\), relative acceptance at a zero pre-affine
reference requires a zero candidate. For lane-dependent
gains or output bias, use a separate weighted or downstream
contract rather than treating this pre-affine ratio as
invariant.

If \(|V-\widehat V|\le d_V\),
\(|\mu-\widehat\mu|\le d_\mu\) and \(V\ge V_L>0\),
a sufficient squared error bound is
\[
          (d_V/B)^2+(1+\epsilon/V_L)d_\mu^2/B .
\]
This follows from rationalizing the square-root difference
and using \(1+\sqrt{A/B}\ge1\).
When only a nonnegative variance term \(\delta\) is omitted,
with numerator centering unchanged, the exact relative test
at allowance \(\tau\) reduces to
\[
                 \delta\le B\,\tau(2+\tau).
\]
This also applies to dropping the regularizer by putting its
size in \(\delta\) and using the unregularized candidate
denominator. A high RMS energy alone cannot justify dropping
a LayerNorm mean correction: a large common offset can
coexist with arbitrarily small centered variance. A sum of
nonnegative RMS block energies admits monotone bounds.
For LayerNorm, rounding or discarding both \(S\) and \(Q\)
requires propagation through \(nQ-S^2\), or certified
within-block variance and between-block mean terms.
An RMS energy cutoff substituted into that cancellation
would miss the second term of the relative error.

## Certifying normalization from streamed moment intervals

The [bounded streaming moment accumulator](FORMAT.md#bounded-moment-state-with-a-growing-exponent-anchor)
returns a physical first-moment interval \([S_L,S_H]\)
and second-moment interval \([Q_L,Q_H]\).
For RMSNorm the exact mean square belongs to
\([Q_L/n,Q_H/n]\), with the original input numerator
unchanged. Using its lower endpoint as the approximate
denominator statistic, the
[separate denominator test](#separate-allowances-for-mean-and-variance)
reduces to
\[
           (Q_H-Q_L)/n
              \le (Q_L/n+\epsilon)\,\tau(2+\tau)
\]
for relative tolerance \(\tau\), provided the
candidate denominator is positive. This condition is sharp
over the supplied interval when the upper endpoint can be
attained. Using it after the row is read is useful only if
the narrow numerators and the chosen output path can still
meet the publication deadline.

For LayerNorm take
\([\mu_L,\mu_H]=[S_L/n,S_H/n]\).
Let \(m_2\) and \(M_2\) be the minimum and maximum
squares on this interval, using minimum zero when it
straddles zero. A conservative variance interval is
\[
       V_L=\max(0,Q_L/n-M_2),\qquad
       V_H=\max(0,Q_H/n-m_2).
\]
The rectangular moment enclosure may include impossible
combinations and can consequently lose useful information near
a constant row. Choose any valid candidate \(\widehat\mu\),
\(\widehat V\), and bound their errors by the maximum
distance to their respective interval endpoints. If \(V_L>0\),
insert those distances into the separate mean and variance
certificate. If \(V_L=0\), the relative test based on this
interval alone cannot use a positive denominator floor.
One can retain a suitably centered summary or explicitly
recover a tighter mean and centered variance from the codes.
A relative contract with an exact-zero reference needs its
own observable zero semantics.

These tests do not implicitly rescale or approximate the
published lane numerators. Add errors from their scale
conversion, approximate reciprocal square root, affine gains
and later layers separately. The interval passed to the test
must describe the chosen finite arithmetic and actual
reference, not solely the exact real formula.

## A causal centering origin can recover a variance floor

Consider the [centered lattice path](FORMAT.md#exact-centered-moment-state-on-a-common-lattice)
on the 4,096-lane class with origin 64. Use one initial
block at step 64 and subsequent blocks at step one, with
all lanes 64 except one lane 65 in a fine block. The
exact raw moments are \(64n+1\) and \(4096n+129\).
The [growing-anchor intervals](#certifying-normalization-from-streamed-moment-intervals)
with fraction counts four and six operate on raw first-
and second-moment grids of four and 64 respectively.
All unperturbed blocks are integral on both grids.
The rectangular enclosure has \(S_H=64n+4\) and
\(Q_L=4096n+128\). Then \(nQ_L-S_H^2<0\), so
this enclosure gives zero as a lower variance bound.
The exact centered moments are \(T=U=1\), with
\(nU-T^2=n-1>0\); the centered route retains the
exact pre-affine LayerNorm result in ideal arithmetic.
An exact raw route supplies the same statistic with
larger registers in the stated comparison.

The reason is a property of the receiving vector node.
A common translation changes neither the centered
numerator nor the variance of LayerNorm, including
with a fixed epsilon and the same affine parameters.
RMSNorm retains the untranslated numerator and is in
general sensitive to the same translation. So is an
unprotected raw reader. For example, a parallel linear
reader \(Wx\) needs \(W\mathbf1=0\) to ignore the
origin, or it must add \(bW\mathbf1\) with the required
arithmetic and deadline. To exploit translation across a
mixed graph, every relevant reader must respect it or
be supplied a legal recovery route. Even at an
invariant receiver, separately changing rounding or
forming the residual after reducing its precision can
break equivalence to the finite reference.

## Shared translation state at a mixed reader cut

Consider represented \(x\in\mathbb R^n\) and a declared
frontier of readers. For a normalized slice, let \(E_g\)
be its fixed gather and \(P_g=I-\mathbf1\mathbf1^T/m_g\)
its centering map for \(m_g\) lanes. Assume fixed positive
epsilon, nonzero affine gains and ideal arithmetic on the
represented inputs. The map after centering,
\[
             z\longmapsto z/\sqrt{\|z\|^2/m_g+\epsilon},
\]
is injective: it preserves direction and its radial
magnitude is strictly increasing, including zero.
Consequently two inputs give exactly the same slice
response if and only if \(P_gE_g(x-x')=0\). This
also holds with a fixed affine preprocessing offset;
replace \(E_g\) with the linear part if preprocessing
mixes lanes. An activation cast, zero gain or zero
epsilon changes the equality test.

For gathers of actual lanes, construct an undirected
graph on the \(n\) coordinates, joining all coordinates
seen in each normalization slice. A zero-centered
difference is constant on each slice, hence constant on
each connected component. Conversely a value constant
on each connected component meets all slice constraints.
Let \(J\) be the matrix of \(k\) component indicators,
including singleton coordinates. Fix a representative
of each component and decompose \(x=r+Ja\) by using
its value as the corresponding entry of \(a\).
The residual \(r\) has zero at the representatives.
The nonlinearity of normalization imposes no further
constraint on \(a\) under this contract, even if the
groups in different readers overlap. With literal
constants in a gather, such as filled padding, include
a fixed vertex with zero change and use indicators only
for components not connected to it.

Stack the other required exact linear readers as \(W\).
Their output is \(Wr+Ba\) with \(B=WJ\). The shared
invisible translations are \(J\ker B\). Among linear
summaries of \(a\) intended to work over all real
inputs, \(\operatorname{rank} B\) entries are necessary
and sufficient. Indeed a summary \(C a\) must satisfy
\(\ker C\subseteq\ker B\) because fixing \(r\) and
changing \(a\) by a vector in \(\ker C\) leaves the
summary unchanged. Taking independent rows of \(B\)
attains the bound. Readers can reconstruct their own
correction from this common summary. If slice maps
include a linear transform, use the common kernel of
the centered maps before intersecting with \(\ker W\);
the component construction is specific to gathers.
The result preserves every declared frontier response.
If a later operation ignores some distinctions among
these responses, a narrower frontier contract may need
less state.

## Convolution origin correction respects padding and nonlinear boundaries

Let \(x_{p,c}=r_{p,c}+a_{g(c)}\) at each valid
spatial position \(p\) and channel \(c\), with one
origin per channel group shared across all positions
read by the convolution. Let \(V(p)\) be the kernel
offsets that address valid positions for output \(p\),
and \(w_{o,c,d}\) the fixed weight for output channel
\(o\) and offset \(d\). If the lowered residual also
uses literal-zero padding, the exact correction is
\[
        h_{o,V(p)}
        =\sum_g a_g\sum_{c:g(c)=g}\sum_{d\in V(p)}w_{o,c,d}.
\]
It is independent of the output position within a
class with the same valid offsets. A full stride-one
3-by-3 same-padded rectangular map of height and width
at least three has at most nine such classes: each
axis has a beginning, an interior and an end. An
interior tile has only one. Their actual correction
vectors may also coincide if the summed weights agree.
A 1-by-1 projection at valid positions always has one
class. The compiler can form the fixed sums once.
Runtime origins are still needed to form the correction.

Alternatively extend the residual to the padded
positions by supplying \(-a_{g(c)}\). Then \(x=r+a\)
holds even at the literal zeros of the original input.
Every output uses the *full* weight sum as its
correction, including at the border. This trades the
extra correction classes for generating and consuming
nonzero padded lanes. It requires the residual format
to represent those synthetic lanes and the lowering
to inject them before its first arithmetic boundary.
Zero-skipping and the DSP or matrix issue calendar
can change. With exact arithmetic both implicit im2col
and Winograd have the same spatial correction. Applying
a padding replacement before a Winograd transform can
affect more than one transformed operand. Moving an
equivalent spatial correction to after the inverse
requires keeping the correct sum before any mandated
final rounding.

The [archived SDXL topology](https://github.com/Vokerlee/tensor-inference-experiments/blob/c308daeb1b1a9aa1f93633bc5c7abbc87dc21f30/reports/statistics/2026-12-20-sdxl-groupnorm-shared-source/README.md)
has GroupNorm1 and the 1-by-1 shortcut consuming the
same raw tensor. A common origin over each *full*
GroupNorm group leaves its exact normalized response
unchanged and induces a single spatial correction for
the shortcut. The following SiLU then also sees the
same input if the normalized values and their casts
are preserved. This does not allow a different origin
for each tile inside a GroupNorm group: examples with
two different tile offsets change the centered input
even if each tile separately has a small residual.

In particular, an origin removed from the *input of
SiLU* cannot in general be restored as a fixed
convolution output bias. For \(\phi(x)=x/(1+e^{-x})\),
the unit-shift differences \(\phi(0)-\phi(-1)\) and
\(\phi(1)-\phi(0)\) are \(1/(1+e)\) and
\(e/(1+e)\), respectively. A following identity
projection still distinguishes them. The 3-by-3
convolution in this cut sees the nonlinear output;
its valid convolution correction would concern a new
origin defined on that output, with its own lifetime
and arithmetic contract.
