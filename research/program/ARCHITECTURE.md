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
