# The value of a late precision observation

[Dissertation map](README.md) · [Receiver accuracy](METHODS.md#deriving-retention-bounds-from-a-final-output-contract) · [Service bounds](SERVICE.md)

A late hardware observation is a candidate only if it can change an
admissible action before the decision deadline. A separate condition
is that its charged opportunities improve on the best eligible
static schedule. Use two controls before engineering a detector.

## Close an impossible observation route first

**Information.** If the late observation can be recovered exactly
from what is already known earlier under the same rounding, it
does not refine the information available to the policy. An early
implementation can reproduce it if it can afford that computation.
It can also postpone the actual decision. This equivalence concerns
information, not price. A late value produced for free by an
already-required operation can still be cheaper than explicit early
reconstruction. When a future observation really distinguishes
histories with different admissible precision, measure whether
that change arrives while the alternative is still executable.
The [conditional bound](METHODS.md#retention-after-accounting-for-a-correlated-branch)
charges the original information needed across that wait.

**Service.** Freeze a numerical contract, the same input domain and
a menu of static and speculative routes. For one speculative route
grant an ideal observer the exact set of required fallbacks for free
and an optimistic lower bound on service, including unavoidable
shadow writes. A lower bound above a feasible fixed schedule rules
out the speculative route under that service hypothesis for any
observer. An exact optimum over the route menu gives the same
conclusion. A failed implementation of an ideal observer only
rules out the compared implementation. This distinction matters
when changing fallback grouping, resident windows or port order.
An oracle's positive margin is a necessary budget to spend on
prediction and correction. It does not establish a realizable
adaptive advantage. Check the strongest admissible fixed
narrow control when every required output already meets its contract.

## An exact feasibility screen for one archived interface

The [SANA late denominator comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/7764d7376825568866d5660549b4b8904901018e/reports/statistics/2026-12-20-sana-late-denominator/README.md)
demonstrates both failures. For its P/V control the denominator
can be computed by summing the already coded row in the same order.
The late denominator adds no information there. In the centered
attention comparison, the mixed-head oracle takes 547,897 model
ticks with the separate retry phase and existing backing, against
a feasible fixed BF16 control at 541,328. This is negative for the
enumerated retries. It does not exclude resident-window or
interleaved repair calendars that change the service assumptions.

There is a stronger exclusion for the fresh backing route.
The archived floor counts a serialized folded projection after
attention. At DMA 32 B/tick, the sum of that projection time and
compulsory narrow-attention DMA service is 481,865 ticks. This
is the DMA branch of the [recorded floor computation](https://github.com/Vokerlee/tensor-inference-experiments/blob/7764d7376825568866d5660549b4b8904901018e/scripts/sana_late_denominator_calendar.py):
the archived 560,345-tick floor for a fresh shadow exceeds the
other resource floor and includes 2,511,360 / 32 = 78,480 DMA
ticks for the write. When the speculative route changes only the
fresh shadow footprint $B$ bytes, that DMA branch alone requires
$$
481{,}865+\lceil B/32\rceil \le 541{,}328
$$
even to tie the fixed BF16 witness. Hence $B\le1{,}902{,}816$ B
is necessary. A strict win requires $B\le1{,}902{,}784$ B.
The raw shadow would have to lose at least 608,544 B just to tie,
before any required retry service or a codec's actual cost.
This exclusion applies to that serialized phase and DMA ledger.
It is an upper bound on the shadow budget, not evidence that
compressing to that size would make the route feasible.

A useful candidate changes the boundary rather than improving the
detector in the ruled-out case. Examples are operands already needed
by another live branch, or argument-resident windows with paid
repair and no newly written shadow. Compare their complete
capacity and time certificates. The existing resident-window
numbers are only lower bounds, so they cannot presently establish
a feasible adaptive gain.

The [ConvNeXt late-admission replay](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-19-convnext-late-admission/README.md)
also shows why static controls matter. At tolerance $1/32$ its
fixed E4M3 control matches the ideal policy on the reported
held captures. At $1/128$ two held rows fail the fixed mode;
the wider issue gap leaves an ideal margin, but the tested
certificate never admits a narrow row at that tolerance.
Both are local numerical contracts, not task-level inference
guarantees. They distinguish a potentially useful observation
window from a mode where a particular detector has nothing to win.

## Keep the trial private until the result is accepted

An argument-resident window eliminates the fresh backing write only
if the original operands and their address lease survive through
all required retries. Its own output traffic can still exceed the
result-port budget. Distinguish two contracts. A speculative path
may write the narrow output and later overwrite repaired heads, or
it may retain the trial in a charged working region and publish the
reference-compatible result once. Keeping the trial private changes
when its output can be emitted and what remains live. It does not
remove the need for the narrow return or the wide repair return.

The [archived narrow profile](https://github.com/Vokerlee/tensor-inference-experiments/blob/3ab8e4654f477ae185f7fd7fc132d3d1c64a2e3d/reports/statistics/2026-12-20-sana-centered-score/result.json)
at rates 32, 128 and 256 B/tick charges 59,968 result-port ticks
before retries. It contains 2,359,296 B of ordinary output writes.
With the folded projection fixed at 431,560 serial ticks and a
541,328-tick BF16 comparator, at most 109,768 result-port ticks can
be spent before projection. If the route keeps the base ledger
and then overwrites each repaired head, let $P$ be the number of
physical repair packet rows and $F$ the number of repaired heads.
Each repair packet row returns 512 B and each repaired head writes
64 B, so the common result port imposes the necessary inequality
$$
4P+\lceil F/2\rceil\le49{,}800 .
$$
Separate writes can cost more than this ideal grouping. This bound
grants all prior repair operands already resident and ignores
detector, issue, alignment and vector costs.

The archived balanced layout with the denominator-and-peak guard
repairs all 36 heads at 1,024 token positions, namely $F=36{,}864$.
The fixed-triple repair uses $P=12{,}288$ packets. Its extra return
work is 49,152 ticks and rewriting the corrected output costs at
least 18,432 more. The serialized projection and result traffic
alone take at least 559,112 ticks, exceeding the comparator by
17,784 ticks. The result is a new lower-bound check on replaying
that traffic under the resident-window hypothesis. It does not
use the separate-phase retry time to exclude every resident schedule.

If the final writes replace the provisional writes instead, and
the implementation stores the chosen output once with identical
payload and grouping costs, this isolated result-port floor
becomes 540,680 ticks. It leaves 648 ticks of headroom on this
resource, before any extra result work. This is a necessary
test, not a calendar: the query state, narrow trial, metadata,
pending result, final write and any wide retry state have to fit
together. The existing window estimates count those capacities
only within their declared model. Moving publication later can
miss an early consumer deadline, and any extra port service
or uncharged working representation must be included.

**Architecture discriminator.** An implementation that can consume
and replace a private trial before committing its output can avoid
the duplicate writes. If the identical schedule can be obtained by
the compiler with the existing buffer and dependency commands, it
sets the static baseline. A hardware commit mechanism is useful
only if it permits that same single publication without introducing
a capacity or deadline violation. Test it against an earlier
certificate, narrower fixed execution on the eligible subset, and
a BF16 escape before issuing a trial. An all-fallback domain should
not be used to claim a benefit from adaptive output accuracy: here
it is a stress case for the physical contract. The model still
needs a smaller-fallback workload with a placed, profitable calendar
to motivate the design.

## The order of commitments changes the memory requirement

Fix a trial and repair calendar, so row $i$ has a known time
$a_i$ when all of its accepted narrow or repaired wide values
are ready. Assume one result port, a nonpreemptive write taking
$p_i$ ticks and occupying $u_i$ bytes of stored result to its
completion, no free shuffle buffer, and a consumer that requires
row order. Let $c_{-1}=0$. The earliest ordered completion times
are
$$
c_i=\max(a_i,c_{i-1})+p_i .
$$
This follows by induction from the two prerequisites. Every other
ordered schedule with these releases completes each row at or
after $c_i$. With pre-existing results arriving at the stated
times and separate unit-slot placement available, the minimum
buffer for complete results under this fixed calendar is
$$
\max_t\sum_{\{i:\ a_i\le t<c_i\}}u_i .
$$
At any time another schedule has released a subset of the slots
released by the earliest schedule. Thus running the earliest
order attains the pointwise lower envelope on completed-row
occupancy. Variable-size contiguous allocation can require more.
The expression excludes raw operands and partially repaired rows,
whose lifetimes must be joined to it. Moving a row's production
earlier or later requires a new release calendar rather than
reusing the fixed-calendar bound.

A single delayed first row can force $W-1$ completed results
to wait in a window of $W$ rows. This holds even when all other
rows are exactly ready from their narrow trial with no repairs.
A small *total* number of exceptions is therefore insufficient
to size this memory. It matters where unresolved rows occur
relative to the consumer's committed prefix. Reordering
independent rows can eliminate that blockage if the next
operation consumes an indexed result in any order. If the
ordering obligation merely moves to a later stage, account
for the state held there. A vector operation that reads one whole
row at a time may allow row reordering while still forcing all
of a row's head components to be ready and each dot product to
stay in its original reduction order.

The archived SANA geometry has 36 heads of 32 components. At
16 bits per accepted component this gives 2,304 B for a fully
materialized attention row. In a hypothetical single-write
256-row window, early completion of 255 rows behind one unresolved
first row can therefore hold 587,520 B of fully materialized
outputs in an ordered raw layout. This is a stress case derived
from the declared geometry, not an observed window or an
additional charge to sum blindly with the existing result
reservation. The same addresses may already be included in that
reservation. The [archived folded projection](https://github.com/Vokerlee/tensor-inference-experiments/blob/0dd966dd531de3ff2be41b1daf20e2e58d7c0ab5/reports/statistics/2026-12-20-sana-projection-bias/README.md)
does not time a native out-of-order indexed consumer together
with resident repair. The architecture comparison must state
which ordering constraint holds at the first receiving stage
and at the visible output. Until that is known, neither the
low repair count nor the single-publication port bound certifies
the needed working storage.

**A usable static control.** If the program can publish a later
row early and preserve its identity and exact per-row arithmetic,
test indexed writes and an out-of-order projection placement
before adding a hardware reorder mechanism. Compare with
delaying narrow trials under a fixed queue quota. Backpressure
may keep the result bank small, but then exact operands and
producer state must remain live or be regenerated. Use the same
two output deadlines, memory accounting and numerical contract
for both controls.

## When rows can be consumed out of order

Consider a receiving subgraph after repaired rows are defined.
Treat weights and common inputs already available before it starts
as immutable. If the subgraph factors into per-index computations
$y_i=f_i(x_i;c)$, with the layout carrying the index $i$, any
permutation of the ready $x_i$ preserves the indexed results.
Run each local operation graph with the same rounding, operand
order and state initialization. No operation of a different row
can modify its inputs or state. Finite reductions *within* a row
therefore keep exactly the same order. This sufficient condition
does not allow reordering the K fragments of one row, nor does
it grant an unordered external interface. If the visible output
is an ordered stream, the result must still wait at some boundary.
If the visible output is a fixed indexed array, an indexed store
can remove that particular ordering dependency.

A shared input produced later changes this result even if the
final work is itself rowwise. If row $i$ needs a statistic $z$
depending on other rows, it cannot publish early whenever the
as-yet unseen rows admit two continuations with disjoint acceptable
outputs for $i$. This is a semantic test. A graph edge can
sometimes be bypassed by proving that the receiving function is
constant over the remaining possibilities for $z$ or by preserving
a sufficient intermediate representation. Merely storing rows at
indexed addresses does not show either property.

### A phase test for linear work before a shared statistic

Consider a stage after some prefix statistics have been fixed.
The remaining output from row $x$ at shared statistic $z$ is
$L(z)x+a(z)$ in a real affine model. Assume a common set $Z$ of
possible $z$ for the rows under comparison and a full-dimensional
open reachable row set compatible with each $z$. A linear
intermediate $Sx$ without a raw fallback is sufficient for every
$z$ exactly when
$$
\operatorname{row} L(z)\subseteq\operatorname{row} S
\quad\text{for all }z\in Z.
$$
Sufficiency follows by expressing every requested row as a
linear combination of the summary's rows. For necessity, a direction
in $\ker S$ that changes $L(z)x$ makes two reachable rows have
identical summaries and different exact outputs at that $z$.
Thus the smallest linear summary dimension is the rank of the
span of all requested rows. If $L(z)=\sum_j\phi_j(z)L_j$ and
the attainable coefficient vectors span all coefficient axes,
the answer is the rank of the vertically stacked matrices $L_j$.
Take a basis of the attainable coefficient vectors otherwise.
This is a linear exact test. Conditional reachability, nonlinear
state, rounded evaluation, throughput and relative tolerance
can all change the physical conclusion.

This gives a direct distinction between two archived receivers.

- The [SANA folded projection](https://github.com/Vokerlee/tensor-inference-experiments/blob/0dd966dd531de3ff2be41b1daf20e2e58d7c0ab5/reports/statistics/2026-12-20-sana-projection-bias/README.md)
  uses a common projected center and query-specific remainder.
  Once common preparations are ready and each query's corrected
  heads are available, the specified projection does not need
  other query rows. It is eligible for the indexed row control at
  the level of arithmetic. The archived tiles and service do not
  certify indexed issue, actual port service, or removal of the final
  external admission order. Both head paths must agree on the
  centered convention and its remainder first.
- The [GRN reciprocal cut](https://github.com/Vokerlee/tensor-inference-experiments/blob/c61a0bc12d9f2ad539ac2ae94e51817e873eaedd/reports/statistics/2026-12-18-grn-reciprocal-retention/README.md)
  has a late common reciprocal after the relevant prefix norms
  are known. With two distinct possible reciprocals on the common
  domain, the affine family $Wx+rWDx$ requires the row span of
  both $W$ and $WD$ for exact linear retention. A single projection
  at an arbitrary provisional reciprocal is not sufficient unless
  it spans both. This explains why early projection can move
  arithmetic out of the wait while retaining both an intercept
  and a slope. It does not show that the resulting FP32 record
  is smaller than the raw row. The original archive uses a stated
  local approximation test and prices the transfer near the
  shared-statistic barrier.

The distinction provides a compiler and architecture screen. Use
an indexed per-row queue only after proving which late quantities
are row local. Where a statistic couples rows, compare sufficient
summaries, retained input and paid recomputation across its cut.
A larger reorder buffer cannot create missing numerical information.

## A one-pass conservative certificate for a scale menu

A histogram that discards lane addresses can merge safe and
unsafe inputs. The [paired-code example](../../notes/supporting/paired-code-observations.tex)
has the same scale, codes and residual multiset on two rows,
but their receiver errors differ. Therefore collecting more
global moments need not make a safe and useful gate. One
possible small observation preserves a coarse distinction
between lanes with different receiver sensitivity. The
following bound allows that proposal to be evaluated before
building a detector.

Let a candidate quantizer round to the nearest integer multiple of
$s>0$ with symmetric saturation at $\pm Ms$. For $a\ge0$ define
$$
f_s(a)=\max\big((a-Ms)_+,\,\min(a,s/2)\big).
$$
For $|x|\le a$ the quantization error obeys
$|Q_s(x)-x|\le f_s(a)$. Inside the saturation interval, zero is
an available level and a nearest level incurs error at most $s/2$.
Outside it, the error is the excess over the largest level. Both
branches are bounded by the displayed monotone envelope. If the
positive and negative saturation magnitudes differ, use the smaller
one for a symmetric bound or collect separate signed bins.

Partition lanes into a compiler-declared set of groups $g$.
For a matrix consumer $W$, give group $g$ a static bound
$v_g\ge\max_{i\in g}\|W_{:,i}\|$ in the chosen receiver norm.
While the original operand arrives, count $H_{gj}$ lanes in group
$g$ whose magnitude falls in bin $j$ with upper endpoint $u_j$.
For every $s$ in the supported scale menu the same counters give
$$
\|W(Q_s(x)-x)\|
\le\sum_g v_g\sum_j H_{gj} f_s(u_j).
$$
This follows by applying the scalar envelope, summing over columns
and using the triangle inequality. The matrix bound depends on
weights and grouping, not on measured activation ranges. A
subsequent vector operation is covered only when its amplification
on the admitted domain has an independently justified bound. Include
finite implementation error and a lower reference-norm bound when
certifying relative accuracy. A cancellation or a small output
norm can make the certificate too conservative.

This is a way to evaluate a scale menu with one magnitude pass,
not a zero-cost observer. The hardware needs group lookup,
histogram updates, storage and a final comparison before the issue
deadline. With fixed bins and scales, tabulate the coefficients
$ v_g f_s(u_j)$ and use conservative rounding in the table and
accumulator. Write down when the last needed bin count arrives.
If the tile must issue earlier, wait only with an accounted raw
reservation, or combine a prefix summary with a proved bound on
the unseen suffix. Scale prediction from prior tiles alone does
not certify that bound. The fixed precision baseline receives the
same input placement and any already available exact statistics.

For a concrete information discriminator, reuse the paired-code
case with $u=1/512$, $s=1/127$ and columns
$(1,0)$, $(0,0)$ and $(0,8)$. Put the last two lanes in different
sensitivity groups. A bin covering $u$ then has charge zero when
it belongs to the second lane and positive charge when it belongs
to the third. The equal maximum and global histogram still do
not discriminate. The bound above can also charge rounding to
the first lane even though its particular value is exactly
represented. Exact equality needs a finer known residual bound
or a certified zero-residue flag. This example proves that the
grouped observation can separate the two histories. It does not
prove that this coarse bound admits either one at the stated RMS
tolerance, or that more groups pay for themselves on a matrix tile.

## Exact scale selection with a bounded exception store

A related one-pass observation can give an exact decision without
a receiver-dependent error envelope. Its objective is different:
select a dyadic scale whose encoded packet can reconstruct the
original operands exactly, with at most a declared number of
original-value exceptions. The decoder must be exact; if the
execution uses integer arithmetic directly, still check the
original multiplication and accumulation contract.

Let the supported scales have exponents
$k\in[k_{\min},k_{\max}]\cap\mathbb Z$ and symmetric signed
integer codes in $[-M,M]$. Write a nonzero finite dyadic source
value as $x=\pm u2^v$ with $u$ a positive odd integer. Then $x$
has an exact integer code at exponent $k$ iff
$$
\left\lceil \log_2(|x|/M)\right\rceil \le k\le v.
$$
The minimum exponent is the magnitude constraint and the maximum
comes from divisibility. Zero accepts every supported exponent.
Both conditions are necessary and sufficient, independent of the
decoder's policy for inexact values. Intersect the interval with
the menu; an empty interval means this lane is always an exception.

Accumulate the counts with a difference table. A nonempty
interval $[l_i,u_i]$ contributes $+1$ at $l_i$ and $-1$ just
after $u_i$. One prefix sum over the scale menu gives the exact
number $N_k$ of reconstructible lanes for every candidate. A
packet with $n$ lanes satisfies its exact payload quota $q$ at
$k$ iff $n-N_k\le q$, assuming a fixed finite exception cost
per lane and all metadata priced separately. For weighted,
known per-lane exception costs, add and subtract that cost
instead of one and subtract from the total all-exception cost.
The running counters make two endpoint updates per input lane
independent of the number of candidate scales. That operation
count does not guarantee two SRAM writes can sustain the input
width; counter collisions, reductions and the final scan must
fit the observed service. Exponents are extracted using
integer comparison and trailing-bit information from the source
format; no runtime general logarithm is required.

For illustration, take source values
$1,1/2,1/4,128,256$, $M=127$ and menu $k=-2,-1,0,1,2$.
The smallest exponent covering the maximum without saturation
is $2$. It reconstructs the last two values and needs three
exceptions. The exponent $-2$ reconstructs the first three and
needs only two exceptions. Thus a quota of two exact escapes
can be met even though range-only scale selection fails it.
This example is about exact reconstruction, not small
relative error or end-to-end task quality.

The count table identifies a feasible scale and the minimum
number of escapes on the declared menu. It does not identify
the exception addresses or preserve their values. If the scale
becomes known only after the whole vector arrives, the producer
must either retain information sufficient for the selected
representation, scan the resident raw input again, or commit
a scale early with a correct bound on future exceptions. The
raw-to-packed transition must count both sides whenever they
overlap. Dense low-bit matrix issues are an additional question:
executing exceptions separately may change the rounding order or
consume more issue slots. Exact decode back to the original
operand is defensible without that arithmetic change, but gives
only a storage or transfer candidate.

The [LTX disclosed-reader comparison](https://github.com/Vokerlee/tensor-inference-experiments/blob/c2e8ece3449f28b353e81cf9d3a6412706e48348/reports/statistics/2026-12-20-ltx-disclosed-reader-frontier/README.md)
already demonstrates a physical cost distinction among reversible
storage layouts. Its encoded sizes and service do not establish that
this interval estimator or its escape policy would win. The
[transition peak test](METHODS.md#peak-during-a-change-of-representation)
and a priced exact decode are required before taking the smaller
escape count as evidence for a smaller bank.

## Reversible storage before the scale is known

Consider two symmetric integer grids $D_0,D_1$ with $2M+1$
points at exponents $k$ and $k+d$, $d>0$. Assume the exact source
alphabet is their union, no values have yet left the converter
for free, and a later operation must recover the raw prefix
exactly. Their intersection has
$$
I=2\lfloor M/2^d\rfloor+1
$$
points, since a coarse-grid index is also a fine-grid index
only when scaling it by $2^d$ stays within range. Put
$L=2M+1$ and $U=2L-I$ for the single-grid and union sizes.
For adjacent INT8 grids with $M=127$, $I=127$ and $U=383$.

If the producer guarantees that the full tile fits one grid
without exceptions, an extendible prefix of $t$ values belongs
to $D_0^t\cup D_1^t$. Both alternatives can be completed using
zero. Exact reconstruction before any free outside observation
therefore needs at least
$$
\left\lceil\log_2(2L^t-I^t)\right\rceil
$$
bits of total state. The independent-lane count $U^t$ would
overestimate the state for this promise, since a prefix cannot
contain values exclusive to both grids.

There is a constructive format close to this count without
revisiting the source. Store the common prefix in the
intersection grid. The first value outside the intersection
determines which grid the remainder must use. Emit the suffix
in that grid and record the scale and the switch position.
The prefix can later be converted by exact integer scaling.
For adjacent INT8 grids, common values fit in seven signed
bits indexed in the coarser scale, and suffix values fit in
eight. For a known packet length $n$, at most
$8n+1+\lceil\log_2(n+1)\rceil$ bits are enough before transaction
alignment. If all values are common, a switch position of $n$
and either grid suffice. This construction presupposes a
guaranteed input domain. A conflicting later word violates it
and cannot be silently discarded. The final header, decoding of
both streams and placement of the switch-dependent layout all
require a schedule.

The situation changes when up to $q$ exact exceptions are
allowed relative to the selected grid. For the first
$t\le\min(n,2q+1)$ values, *every* prefix in the union
alphabet is still extendible: between the two exclusive sets,
at least one count is at most $q$. Choose the grid for which
that smaller set is the exception set and complete with zero.
Consequently any exact late-choice scheme on this enlarged
domain needs
$$
\left\lceil t\log_2 U\right\rceil
$$
state bits at such a cut. With adjacent INT8 grids this exceeds
$8t$. The state includes counters and any side information
retained by the choice logic. Access to an external copy or an
independent late source of exact bits changes the result. A
uniform nine-bit dictionary on the union is a simple upper
bound per word, but the eventual sparse exception format and
its transition still have to be charged.

This gives a design distinction. With the no-exception
promise, the first exclusive word resolves the scale and
permits a short shared prefix. With exceptions, an exclusive
word can be an escape instead, so that same early decision can
lose the guaranteed quota. A circuit that counts the best
final scale cannot by itself compress the entire undecided
prefix to one fixed eight-bit token per value on all legal
inputs. The result applies to exact reconstruction, not to
narrow arithmetic that may tolerate a lossy substitute. The
[reversible-prefix note](../../notes/others/decisions/reversible-return-prefix-20261218.tex)
supplies a related way to split original bits into an early
and a later transport state. A comparison should price these
representations and raw retention under the same release time,
rather than comparing only final encoded lengths.

## When a software descriptor can permit early commitment

Return to the [two-grid exact contract](#reversible-storage-before-the-scale-is-known):
every complete input has at most $q$ exact exceptions under at
least one grid. Both grids have common values and each has
values exclusive to it. In the prefix already read, let $e_i$
count exceptions relative to grid $i$. There are $m$ words still
to arrive. Assume all suffixes over the declared union alphabet are
legal when they meet the complete-packet promise.

A scale $i$ is safe to commit now for **every** reachable suffix
if and only if
$$
e_i\le q\quad\text{and}\quad
\big(e_{1-i}>q\quad\text{or}\quad e_i+m\le q\big).
$$
A prefix already over quota cannot be repaired by later arrivals.
If the other grid is over quota, only grid $i$ can satisfy the
given promise. Otherwise the unseen words can all be exclusive
to the other grid. This remains a legal completion for the
other grid and makes all $m$ words exceptions for grid $i$.
The bound $e_i+m\le q$ is then both necessary and sufficient.
The proof conditions on a reachable prefix. A prefix over quota
for both grids violates the original input contract.

This gives a sharp timing obstruction. For $n\ge2q+1$ an
adversarial legal packet can send $q$ words exclusive to each grid,
follow them by common words, and choose its last word in either
exclusive set. Both grid choices remain possible before that last
word, and neither is safe irrevocably. Thus a promise that one
scale works cannot by itself support an earlier irrevocable packet
issue. An exact label of the chosen grid supplied before issue
removes this ambiguity. Establishing that label from the actual
producer may itself require a pass, state, or an arithmetic
invariant. Metadata is useful only if it is available before
information is destroyed and is priced.

### Separate guarantee, prediction and consumer identity

A compiler can supply a **guaranteed format** if the producer's
operation and declared inputs prove that the selected grid stays
under its exception quota. For this use, the descriptor changes
the reachable input set at the consumer. A measured tendency
or smoothed range does not exclude other legal inputs. It can
prioritize an attempt while two exact alternatives remain
recoverable. It cannot safely replace the guarantee without a
priced verification and restoration path. In an automatic mode
the hardware follows the current prefix bounds and uses a
reversible or wide path while both choices remain possible.
A fixed wide mode is the required control when extra late state
or checking outweighs any narrow benefit.

A descriptor can also identify the *future consumer* while
leaving the source support unchanged. This may remove a response
obligation, rather than establish a bound on magnitudes. The
[archived panel-hint control](https://github.com/Vokerlee/tensor-inference-experiments/blob/83f0682e0a248b134721bd1b628a77c15e5ff4ce/reports/statistics/2026-12-19-panel-hint-receiver/README.md)
shows why the best hint can change with the receiver. A partition
that exposes the common component gives the smaller early state
in its ReLU comparison, while the other partition wins for the
centered receiver. Delaying the hint leaves earlier state intact.
This is evidence about receiver obligations on a finite
controlled graph, not evidence that a suggested quantization
scale guarantees range or exactness.

A usable software and hardware contract records both the
descriptor's meaning and its visibility event. One example is
a validated operand-format guarantee emitted with the first
packet by a producer whose exact range is structural. A second
example is a model-known lowering hint with a proved output
contract and calibrated *hardware service*, requiring no fitting
to the model's activation distribution. A prediction-only hint
can share the same encoding only if the hardware distinguishes
its weaker guarantee and retains the required fallback. Compare
any new descriptor to an existing configuration or dataflow
flag under the same numerical obligations and port budget.
