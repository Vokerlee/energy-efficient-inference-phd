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
