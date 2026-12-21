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
