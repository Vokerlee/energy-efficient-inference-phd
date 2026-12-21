# A lifetime contract for matrix result storage

[Dissertation map](README.md) · [Graph and service bounds](SERVICE.md) · [Plan](PLAN.md)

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
