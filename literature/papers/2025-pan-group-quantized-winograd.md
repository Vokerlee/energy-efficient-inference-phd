# Data-Free Group-Wise Fully Quantized Winograd Convolution via Learnable Scales

- Citation key: `pan2025groupwinograd`.
- Authors: Shuokai Pan; Gerti Tuzi; Sudarshan Sreeram; Dibakar Gope.
- Source: [primary source](https://arxiv.org/abs/2412.19867v2).
- Publication: CVPR2025; reviewed author version2, 2025-04-01.
- Reviewed: 2026-11-24. Status: **primary full-text focused reading**.
- Reading focus: Sections3–4, Algorithm1 and Appendix13; results not reproduced.

## What it establishes

Combines fully quantized Winograd with dynamic group min/max activation scales.
Balances transform-domain ranges using learned diagonal transform scales; one
scale set is optimized across layers using synthetic Gaussian or uniform inputs.
Includes optimized group-quantized matrix kernels and evaluates diffusion models.

## Relevance and limits

Winograd plus dynamic group quantization for diffusion is direct prior art.
Data-free here excludes natural calibration images but still includes offline
scale optimization; it is not autonomous current-tile transform selection.
CPU kernel/quality results do not establish this target array's energy, buffers
or output-interface cost. Removing domain-specific calibration does not alone
prove distribution-independent model fidelity. Runtime post-product encoding,
separate transform stages and learned preparation must be compared explicitly.

## Quantization placement clarification, 2026-11-30

Equations14–16 explicitly quantize spatial inputs before the input transform,
requantize transformed operands and quantize products before the output transform.
Current activation min/max scales are computed during the forward pass. Thus
pre-transform quantization itself is already covered, alongside offline learned
diagonal transform scales. A fixed-integer shift/add implementation must compare
scale sharing, alignment, buffering and traffic, not claim a new placement rule.

## Inverse and kernel contract refresh, 2026-12-05

Re-read primary Sections3.2–4.1, equations14–16 and Appendix13. The inverse
requantizes the Winograd-domain product, with dynamic activation min/max;
learned transform scales address its coordinate-range imbalance. The CPU
kernels also reuse operands across output channels, reorder prepared weights
and reduce explicit SIMD reductions. Those optimizations are established
baselines, rather than costs that a new method may ignore.

An exact integer inverse using scales shared across all transform coordinates
has a different numerical contract: avoid attributing improvement simply to
removing that product requantization. Its coarser original-input groups can
lose quality, and exact wide terms require extra products/banks. Compare the
complete quality/resource frontier, including preparation and output lifetime.

## Live ranges versus exact storage refresh — 2026-12-06

Re-read primary Sections3.2–4.2, especially the text after equations14–16:
activation min/max scales are recomputed during the forward pass. Do not call
this an offline-only activation method. Prepared transform scales are a separate
part of the approach. Lossless retention of an already rounded integer stage
has a different arithmetic contract from introducing another quantization step,
but preserving that contract does not prove better quality against the original
network or lower total cost than this comparator.
