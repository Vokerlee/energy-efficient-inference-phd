# When should the activation record move to the memory side?

**Series.** [Family](../SERIES.md#family)

**Status.** Constructive decision at a fixed output contract. The
calculation below gives a reason to compare two placements and a
condition for rejecting both. It does not assert a device speedup.

**Basis.** [Certify the required answer](../../results.md#one-schedule-for-every-storage-cut),
[identify which reads may replace an early signal](../../results.md#when-an-address-can-replace-advance-information)
and [compile the complete stream](../../results.md#storage-and-traffic-in-one-program).
The [implementation and checks](https://github.com/Vokerlee/tensor-inference-experiments/blob/d314dd9eb94a36aaa1cbaefca7df67d4c304ff8b/reports/statistics/2026-12-25-activation-prefix-storage/README.md#packed-execution-of-the-17-row-case)
use the same input rows and the same output positions for both placements.

## What to derive from a graph

1. **Start from the joint output.** A producer supplies rows to a
   branch that retains the original and a later numerical operation.
   Trace the outputs required after both matrix and vector readers.
   Prove which labels are sufficient and which must be recoverable.
   For signed orthogonal projection plus a sum, the separation in
   [section 3 of the proof](../../../notes/core/compiling-activation-storage-through-a-late-choice.pdf)
   gives a sufficient condition for recovering every label through a
   leaky rectifier. Ordinary ReLU admits a collision. Recheck the
   contract after changing the vector path, even with identical GEMMs.
2. **Give ordinary software its best legal schedule.** List surviving
   copies, admissible producer permutations and releasable storage at
   each arrival. Count the raw reads still available before consumption,
   including bank conflicts, recomputation and the drain opportunity.
   For each schedule form the packet-to-slot graph. If all rows can be
   served, stop. There is no missing input to protect. If the original
   must be kept only to enable this method, charge its full lifetime.
3. **Compile a specific choice.** Partition the requests only by
   information available before writing. Run
   [stream_plan](https://github.com/Vokerlee/tensor-inference-experiments/blob/d314dd9eb94a36aaa1cbaefca7df67d4c304ff8b/scripts/activation_replay.py)
   per group. A deficient subset excludes the target. Otherwise compare
   its entire occupancy profile with free storage and verify address
   visibility, row order and cell update service. A failed implementation
   is a general exclusion only where a converse covers the alternatives.
4. **Price the same execution.** Read the marked rows of that program.
   Each needs a second label during replay. If combining labels after a
   link, send the joint information. If combining them before it, provide
   a writable cell, arithmetic, update forwarding and the last output
   opportunity there. A vector processor meeting these terms is already
   an implementation. Price any earlier transfer of the record separately.

## One choice that changes sign

Take 17 live 128-lane byte rows, one shared offset from 0 to 16,
a 64-byte record and 16 single-row reads. Each slot can read its own
row or the next. The final row can be issued out of order. Let the
largest early message group have size $L$. In the slot model,
$p$ initially blocked arrivals and $s$ late-selectable addresses
require $L\le\min(17-p,s+1)$ for a balanced assignment.

For one fixed omission the raw row is sufficient. There is also a
stronger software alternative. In a group of $L$ offsets, each of
the 15 boundaries per offset occurs at a distinct scalar input.
Monotonicity then gives $15L+1$ distinct joint responses. The
[blind program](../../../notes/core/when-late-address-control-replaces-early-information.pdf)
needs at least $\lceil128\log_2(15L+1)/8\rceil$ whole bytes
for the missing row. Dense packing can represent this many states.
Its conversion and addressing costs are separate. At $L=5$ this is
100 bytes, so comparing only against 128 would exaggerate the gain.

Let $c_R$ and $c_M$ be any other bytes crossing the **same link**
for remote and memory-side recovery, respectively. Include the
initial record if it has to cross. At the one-cell target, the
packet-local remote program and the constructed memory-side program
use the following payloads.

$$
 B_R=16\cdot64+16(L-1)+c_R,\qquad
 B_M=17\cdot64+c_M,\qquad
 B_R-B_M=16(L-5)+c_R-c_M .
$$

| Early bits | Largest group | Remote replies | With recovery at the source | Difference before other transfers |
|---:|---:|---:|---:|---:|
| 0 | 17 | 1,280 B | 1,088 B | +192 B |
| 1 | 9 | 1,152 B | 1,088 B | +64 B |
| 2 | 5 | 1,088 B | 1,088 B | 0 B |
| 3 | 3 | 1,056 B | 1,088 B | −32 B |
| 5 | 1 | 1,024 B | 1,088 B | −64 B |

With two early bits and equally priced placement the payloads tie.
The remote program still requires four 80-byte replies. A 64-byte
link limited to one reply per slot cannot supply them. Even if it
has a final transmit slot, an encoder with no state between reads
cannot resolve the deficit. A source that updates the existing cell
can. Conversely, if only the remote record crosses this link once,
add 64 bytes to its column. The payload tie then occurs at $L=1$.
These are different placements of the same computation.

## A different prediction for two activation scales

If the only late choice is between two scales, the same method
compares **blind and selectable addresses** at a remote decoder.
This is a different comparison from moving recovery across a link.
For independent rows and different response cells at every input,
section 5 of the [proof](../../../notes/core/compiling-activation-storage-through-a-late-choice.pdf)
shows that a saving in retained information reappears exactly
in the replies at the two optima, when disjoint omissions exist.

With unsigned steps one and two, truncation and four-bit saturation,
one lane has 16 individual labels and 24 possible pairs. This gives
the following analytical endpoints for the same 17-row calendar.

| Address choice | Retained record | Packet-local replies |
|---|---:|---:|
| Fixed | 74 B | 1,024 B |
| Selected after writing | 64 B | 1,034 B |

The joint row uses base-24 packing. This is a capacity comparison.
Do not assume it meets the conversion deadline. The executable
test above covers integer offsets, not this scale example.

Two preconditions matter for transfer to prior results. The
[late activation rule](../../results.md#distortion-under-limited-early-memory)
scores errors in the requested code. A final decision may merge
those codes. The [trained projection](../../applications.md#trained-terminal-test)
distinguishes constructed input pairs, without showing that a
single request identifies every label on a product of rows.
Neither result licenses importing the table directly.

## What would justify changing an accelerator?

A discriminating configuration has a free 64-byte cell after 12
arrivals, two early bits, at least four late choices, and exactly 16
legal source reads. The last output slot can transmit but cannot
access the source bank. The largest group then needs five producer
conversions, twenty replay conversions and eight row XORs. The four
dual conversions must fit their particular slots. A practical proposal
is to let the vector path update a small record at the memory port.
Prefer the existing vector path if it meets those deadlines.

On an example machine with 64 MiB on die, 2 MiB shared by matrix
arguments and 2 MiB for results, identify the bank and lifetime of
each live object before counting free bytes. The 2,176-byte original
is separate from the record. A 64-byte internal link is a design
case. The 256-byte matrix input can instead take 128 expanded BF16
values or 256 FP8 values. Unpacking a four-bit row for BF16 still
uses the entire input beat. The projection produces 128 FP32 words
per full result row. The proposed offset path gives no extra matrix
issue throughput by itself.

**Limit.** Reject a hardware requirement if an unmodified program can
read the last row in the drain slot, pack two rows into one authorized
read, regenerate a missing row, move the conversion past a cheaper
reader or accumulate locally on time. If the graph fixes the offset
before writing, one ordinary label suffices. If its result tolerance
merges responses, redo the first step. A design claim needs a graph
where these alternatives fail at the same delivered accuracy.
