# System and Method for an Optimized Winograd Convolution Accelerator

- Citation key: `janedula2019inlinewinograd`.
- Inventors: Pradeep Janedula; Bijoy Pazhanimala; Bharat Daga; Saurabh Dhoble.
- Publication: US20190042923A1, application15/670,359; published2019-02-07.
- Applicant: Intel Corporation.
- Source: [published application text](https://patents.justia.com/patent/20190042923).
- Related record: [subsequent grant US10990648B2](https://patents.justia.com/patent/10990648), issued2021-04-27. These are one patent family, not independent demonstrations.
- Reviewed:2026-12-09. Status: **focused reading of the reproduced application text**, especially Winograd Convolution Accelerator Architecture, Bandwidth Optimized Hardware to Compute Winograd Kernel Transforms, Tables1–2, descriptions of Figures19–23, and claims8–14. Original page images and circuit drawings were not inspected.

## Mechanism and relevance

Stores compact, partially prepared kernel values rather than fetching fully
expanded Winograd weights. One phase moves division into preparation without
increasing the kernel's element count; the hardware completes the transform
with additions and shifts. The F(4,3) example describes eight adders for the
one-dimensional weight transform and reuse of intermediate sums. Transformed
weights can be shared by multiple compute units within a tile.

This establishes inline weight generation and preparation/runtime splitting as
hardware comparison points. Assess activation quantization and convolution
lowering against compact-weight delivery as well as an expanded-weight cache.

## Comparison limits

Compact backing storage does not eliminate expanded weight delivery to the
matrix core. Count backing fetches, transform operations, local writes and
matrix programming separately. No target energy, rate or quality result was
reproduced. The inspected sections do not establish our current-input precision
policy or equivalence to independently rounded per-coordinate INT8 weights.

The HTML formulas contain indexing/scaling inconsistencies around the endpoint
in Table1 and the displayed modified transform. Do not copy coefficients or
infer finite-precision bit identity without checking the original publication
and specifying division, shifts, rounding, saturation and intermediate widths.
