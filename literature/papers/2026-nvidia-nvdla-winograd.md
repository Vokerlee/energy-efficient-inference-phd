# NVDLA v1 convolution pipeline and Winograd mode

- Citation key: `nvidia2026nvdla`.
- Author: NVIDIA.
- Source: [official unit description](https://nvdla.org/hw/v1/ias/unit_description).
- Reviewed: 2026-11-24. Status: **primary documentation, focused reading** of Convolution Pipeline, Direct Convolution and Winograd Convolution; release scope `nvdlav1`. Refreshed 2026-12-04 with focused reading of CMAC and CACC working flow, buffering and backpressure.
- Refreshed 2026-12-05: [precision-preservation programming documentation](https://nvdla.org/hw/v1/ias/precision.html), focused converter, convolution and FP16-error sections.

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
