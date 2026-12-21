# NVDLA v1 convolution pipeline and Winograd mode

- Citation key: `nvidia2026nvdla`.
- Author: NVIDIA.
- Source: [official unit description](https://nvdla.org/hw/v1/ias/unit_description).
- Reviewed: 2026-11-24. Status: **primary documentation, focused reading** of Convolution Pipeline, Direct Convolution and Winograd Convolution; release scope `nvdlav1`. Refreshed 2026-12-04 with focused reading of CMAC and CACC working flow, buffering and backpressure.
- Refreshed 2026-12-05: [precision-preservation programming documentation](https://nvdla.org/hw/v1/ias/precision.html), focused converter, convolution and FP16-error sections.
- Refreshed 2026-12-05: focused primary reading of Convolution DMA, Convolution Buffer and Convolution Sequence Controller for compressed weights.

## Contribution and relevance

Documents a convolution pipeline with shared activation/weight buffering,
precision-dependent MAC resources, a separate accumulator and optional
Winograd transforms. Atomic work dimensions depend on precision; they are not
an arbitrary giant matrix multiplication.

## Comparison boundary

Useful implemented architectural baseline for accounting across DMA, feeder,
MAC and accumulator boundaries. Optional features and resource sizes vary by
release/configuration. Do not transfer its integer dimensions, memory sizes or
throughput to another accelerator. This documentation establishes design
behavior, not an energy measurement of our proposed configuration.

## Output-lifetime baseline, refreshed 2026-12-04

In Winograd mode, CMAC performs the inverse post-additions before forwarding
spatial partials to CACC. CACC prefetches prior sums, adds arriving partials,
and writes its assembly SRAM; completed channel operations move through a
separate delivery buffer. This is an existing alternative to materializing
all transformed coordinates and reducing them later.

The documented assembly read/store loop takes at least 11 cycles; stripe
sizes, prefetch and credit backpressure are therefore part of the schedule.
Internal accumulation does not mean zero memory traffic or feedback latency.
Conversely, an oracle storing every partial does not prove a required spill.
Compare the actual boundary before attributing savings to partial compression.
The document uses inconsistent FP44/FP48 naming across prose and tables;
verify RTL before adopting an exact floating accumulator format. These facts
are scoped to the documented release, not another accelerator's timing.

## Affine corrections and arithmetic contracts, refreshed 2026-12-05

NVDLA documents integer offset/scale/shift conversion, with rounding ties
away from zero rather than nearest-even. Software programs converter registers;
this is not evidence of autonomous input-dependent range selection. The
Winograd pretransform has an integer truncation stage; weight conversion is
software-owned and does not permit an offset.

For offset-coded inputs, padding must encode real zero consistently. The
convolution output correction uses sums of the **quantized** weights, separately
for each output channel; SDP ALUs apply that correction. Scalar/vector
weight-sum compensation therefore already has a hardware precedent. Arbitrary
live offsets per transformed plane are not established by this documentation.
It also gives error tolerances for FP16 direct and Winograd convolution rather
than assuming floating bit identity. A new exact integer recoding experiment
must keep its own rounding, accumulator-width and padding contracts explicit.

## Compressed-buffer boundary, refreshed 2026-12-05

CDMA fetches compressed weights and their WMB/WGS metadata. CBUF retains
weight and WMB buffers; compressed mode reserves bank 15 for WMB, reducing
the banks available to weights and activations. CSC_WL reads the buffered
weights and decompresses them before delivering values to CMAC.

This is an established compressed-resident buffer with a loader-side decoder,
not evidence that every compressed operand must first be expanded into dense
argument SRAM. A comparison should price both dense-bank materialization and
inline decoding, including metadata capacity and final coefficient delivery.
CDMA's documented reads are 64-byte aligned; that is a release-specific
architectural fact, not a universal transaction size or an energy result.


## Atomic mapping and conversion boundary, refreshed 2026-12-06

Focused rereading of Winograd Convolution/Table45 and the
[official memory-format rules](https://nvdla.org/hw/format.html).

The native Winograd atom groups4x4 spatial coordinates with4 channels per MAC
cell. It first sums channel products into16 coordinate partials, then performs
the inverse transform to produce4 spatial partials. This differs from a generic
64-product dot reduced to one scalar. Native Winograd grouping and inverse
reduction therefore already have a hardware precedent; a matrix-interface
extension must identify its actual difference.

The format rules specify corresponding transformed-weight cube mappings and
restrict convolution-pipeline precision conversion to image-input mode. They do
not document autonomous BF16-to-INT8 range selection in Winograd mode. Programmable
conversion registers elsewhere do not establish that particular mechanism.

For our comparison, source packing, reduction shape, output rate and retained
partial state must be evaluated together. Do not transfer the documented atom
or assume its output handling fits an unchanged128-scalar matrix-result port.
The arithmetic multiplication reduction alone does not establish end-to-end
speed or energy; these conclusions remain release/configuration specific.


## First-stripe zero selection, refreshed 2026-12-08

Focused rereading of the official CACC working flow, step2: the prior
accumulative sum is zero for a first stripe. The same flow still describes
prefetch, an adder and assembly SRAM writes. It therefore establishes a
first-contribution zero-selection precedent, **not** proof that a particular
implementation suppresses every first-stripe SRAM read, initialization write
or floating-point addition.

A first-write comparison should explicitly distinguish zero selection from
payload-read/initialization elision. For a finite FP32 contribution under
round-to-nearest-even, copying an initial negative zero differs from adding
positive zero. Canonicalizing FP32 zeros before the typed store can preserve
that recurrence; canonicalizing after narrowing can incorrectly erase the
sign of a negative nonzero value that underflows. This is a requirement of
the declared numerical comparison, not a feature attributed to NVDLA.

Charge predicate/control state, finite metadata/zero-processing resources and
all subsequent K updates when evaluating such a bypass. This focused refresh
does not establish autonomous precision selection, new full-model accuracy
or physical energy savings. The primary source remains the documented
`nvdlav1` release and its configuration-specific accumulator.

## Convolution to SDP control, refreshed 2026-12-21

The [register programming model](https://nvdla.org/hw/v1/hwarch.html#ping-pong-synchronization-mechanism)
allows software to configure each register group before setting its
enable field. Enabled groups do not accept changes until completion.
In [online elementwise processing](https://nvdla.org/hw/v1/ias/unit_description.html#element-wise-layer),
SDP can consume the convolution output directly while fetching the
second operand from memory. The CACC output is already rounded
and clipped to 32 bits and passes through delivery SRAM. Thus
software-controlled fusion avoids a compulsory memory checkpoint
between these stages while preserving a real buffering and
arithmetic boundary. The documentation provides no data-dependent
receiver choice within one enabled group.

The [documented tie rule](https://nvdla.org/hw/v1/ias/precision.html)
matters when comparing against rounding the joined output.
The [control comparison](../../research/program/ARCHITECTURE.md#nvdla-fusion-as-a-static-control) distinguishes the early operation
choice, availability of its second operand, and loss of
information at the CACC formatter. It is an architectural
control and an analytic arithmetic check, not a performance
measurement of NVDLA.
