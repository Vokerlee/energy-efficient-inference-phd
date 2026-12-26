# Which delivery orders should an accelerator expose?

**Series.** [Family](../SERIES.md#family)

**Status.** Conditional design choice from the [source-order law](../../results.md#source-order-and-auxiliary-traffic).
A compiler or a DMA descriptor may implement the same order. No new
instruction, port or compute mode is assumed.

**Basis.** [Directed window proof](../../../notes/core/memory-across-unfinished-convolution-windows.pdf) ·
[Traffic proof and graph construction](../../../notes/core/when-source-order-can-replace-memory-traffic.pdf) ·
[Trained filter and software stack](https://github.com/Vokerlee/tensor-inference-experiments/blob/8898fc3c48969d5d8bd00c352f07d9083f225c79/reports/statistics/2026-12-25-sdxl-window-frontier/README.md#one-shot-producer-and-auxiliary-memory).

## What a scheduler needs from the numerical proof

The [constructed pair](../../results.md#two-dense-filters) gives identical
inputs to a descriptor based only on graph edges, tap ranks, widths,
weight histograms and row limits. No function of that descriptor can
predict both optimal traffic rates. This includes the case where the
scheduler selects the best ordering given those descriptors.

- [Stencil evaluation](../../../literature/papers/2012-hupp-star-stencils.md)
  explicitly discusses which compression freedom is lost.
- [Direct convolution](../../../literature/papers/2022-chen-convolution-communication-bounds.md)
  prices specified updates. [Partial accumulation](../../../literature/papers/2025-papp-partial-computations-pebble.md)
  can change legal evaluation orders within a specified graph.

A compiler that sees the actual coefficients can prove the integer
rewrite and then schedule a different graph. This is the intended
positive control. The distinction concerns what proves the need for
a record before scheduling and when every exact implementation is
forced to carry information. It does not claim that schedulers
cannot use proven rewrites.

## When delivery can limit the saving

For the [two-endpoint law](../../results.md#two-ordered-interfaces),
first determine the last mandatory packet boundary. With one visit,
the proved capacity interval and both numerical tests, a target of
O(N^(1+a)) auxiliary transfers, 0 ≤ a ≤ 1, requires order N^(1−a)
selectable rows at **each** endpoint. Those ranges suffice. For
example, expanding just the input range leaves the growth rate
quadratic if output delivery remains row by row.

Apply this test only after allowing legal fusion. A write-only
destination with arbitrary coordinate writes has no narrow delivery
range. A serial reference loop does not establish a packet interface.
Use the finite source bounds below separately. The new asymptotic
receiver argument does not imply the same finite thresholds.

## When a live tensor replaces the auxiliary store

The [adaptive replay result](../../results.md#adaptive-spatial-replay)
combines actual repeated visits and auxiliary transfers. A replayable
source can substitute for the sequential side store in the band
program. It does not improve the order of growth even when demand
addresses depend on later values. This holds under the proved
numerical conditions, mandatory visits and orders of first visits
and final packets. Recompute the bytes and issuance costs separately.
Use the finite fixed-order counts below only with their original
restrictions.

## Decision at a glance

A local producer sends each site once. One controller reads a small
local store. Only explicitly paid messages can change a second
store. Outputs are final, coordinate tagged and may arrive out of
raster order. Prices below count auxiliary lines in this model.
Each option uses the same proposed W8A4 rule and BF16 receiver.

| Evidence available to the designer | Consequence |
|---|---|
| A producer can reach only row f + 71, where f is the first incomplete row | Even a data-dependent order requires at least 1,120 writes in the worst case. A target of 1,060 transfers is impossible. |
| A producer can supply the two prescribed regions and the receiver accepts the output order | A stack and ring suffice in 530 writes and 530 reads. The transposed schedule needs row reach 512. The gap between 72 and 512 remains open. |
| Only 48,128 auxiliary bytes are available at the same local capacity | A raster ring fits. The stated split needs at least 96,886 auxiliary bytes. Do not select it. |
| The controller already has freely addressable space for the entire ring | A packed raster can remove this particular traffic bottleneck. Recheck where the hardware accounting boundary actually lies. |
| Extra BF16 source visits are legal | Compare with [software replay](../../applications.md#window-replay). A fixed raster replay plan still pays in writes or repeats. The argument does not price all future-dependent addresses. |

The example uses a fast capacity of 128 KiB and 256-byte data lines.
The transfer target is the cost of the constructive alternative.
It is not a measured deadline. Its row reach is an address range,
not a requirement to keep that many rows in fast storage.

## A compiler procedure for a local graph

1. **Fix the receiver and the atom of access.** Determine whether the
   observable result is the convolution output, an add, a normalized
   tensor or a quality requirement further downstream. Check which
   early values can occur together. Derive a bit lower bound using legal
   future inputs and a sufficient record by construction.
2. **Ask where a region ends.** A first-phase output prefix of length
   k needs an input prefix of at least k plus the horizontal right
   radius. Propagate this condition through each branch. The farthest
   left request in the second phase fixes the shared retained interval.
   A pointwise operation can move the saved column to a narrower record.
   Use [the weighted fanout comparison](../../../literature/papers/1991-leiserson-retiming.md)
   only after checking that one record serves all those uses.
3. **Compile two alternative programs.** Try a direct raster and a
   bounded range of row choices. For each, include row queues across
   joins, retained columns, residual values, weight residency, line
   packing, address control, stack traffic and output order. Include
   ordinary tiling, rereads and recomputation when available.
4. **Reject a false saving.** A raster-to-stripe permutation adapter
   can require a quadratic backlog. If a legal software program meets
   all obligations, the result belongs in scheduling. Only an unmet,
   externally justified requirement can motivate a hardware change.

## What happens at a matrix interface?

A direct implementation computes the nine tap products after the
window exponent is known. A 128-lane input digit vector and an
integer W8 filter can be represented exactly as BF16 values. Even
the sum of absolute products for a 3 by 3 window of 128 channels
is bounded by 9 × 128 × 7 × 127, below 2²⁴. If the dot actually
accumulates these integers exactly in FP32, there is no need to
assume an INT4 array. The final scaled sum and bias still require
the specified rounding. The fast store must support expansion and
repeated local reads. A capacity witness can serialize these
operations and therefore supplies no issue-rate guarantee.

An implicit im2col path can assemble the nine vectors on demand.
For Winograd F(2,3) in two dimensions, a common quantized input
patch allows 16 products per channel pair for four outputs before
transform costs. Different window scales require proving that the
transformed values can be shared. Processing a separate transform
per distinct scale is one control. Charge the transforms, precision
growth and delivery. A different rounding boundary changes the test.

## Why this is not yet a whole-block result

In the [SDXL shape trace](https://github.com/Vokerlee/tensor-inference-experiments/blob/8898fc3c48969d5d8bd00c352f07d9083f225c79/reports/statistics/2026-12-01-decoder-source-consumers/sdxl-source-consumers-options-20261201.json.gz),
GroupNorm at 155 feeds SiLU, inactive dropout and the convolution
at 158. At 159 a skip from storage 250 is added. Division by one
and GroupNorm follow. Both normalizers have global spatial consumers.

An already materialized normalized input permits address selection,
but also permits rereads. For a stream, state how statistics were
obtained and which input survives. The output must meet its skip
at the right address and preserve the reduction order of the next
normalizer, unless its arithmetic contract allows a change. A gain in
the middle can be consumed entirely by either neighbor.

[Global histograms](../../results.md#fixed-histograms-in-a-raster)
can be fixed without removing the raster obstruction if the inputs
admit independent spatial permutations within channels. Check that
closure and the attainable alphabet separately. A trace of GroupNorm
proves neither. Exact reduction order also matters.

[The two reduction programs](../../results.md#neighboring-reductions)
preserve a prescribed tree or a prescribed serial order in each
comparison. Switching orders can reverse their traffic ranking.
When the entire ring fits, ordinary software is sufficient for
this capacity question. The trace cannot select the physical
memory budget or the reference tree for us.

**Limit.** The proof prices a particular communication boundary.
The coefficient prediction used known spatial geometry. The order
law, transposed schedule and graph construction were derived after
that test. They are mathematical consequences and controls. None is
an independent end-to-end hardware or generation-quality result.
