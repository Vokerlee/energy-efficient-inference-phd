# Algorithm/architecture solutions to improve beyond uniform quantization in embedded DNN accelerators

- Citation key: `pedram2022partialsumencoding`.
- Authors: Ardavan Pedram; Ali Shafiee Ardestani; Ling Li; Hamzah Abdel-Aziz; Jun Fang; Joseph Hassoun.
- Publication: Journal of Systems Architecture 126, article 102454, 2022.
- Source: [publisher preview](https://www.sciencedirect.com/science/article/pii/S1383762122000479), [DOI](https://doi.org/10.1016/j.sysarc.2022.102454).
- Screened: 2026-12-07. **Publisher-preview reading**, abstract, introduction and Section 4 excerpt; complete methods/PDF unavailable. Results not reproduced.

## Mechanism and comparison boundary

Combines piecewise linear quantization, magnitude-based partial-sum encoding
and flexible mixed-precision inner-product hardware. The introduction states
that partial-sum encoding preserves selected significant bits while discarding
less significant bits. Reported accuracy preservation is not proof of bitwise
preservation of every intermediate.

This is direct prior for narrowing matrix-result storage and reducing its
movement. Compare separately with proven lossless integer bounds for a specific
quantized subproduct. Both need concrete packing, conversion, alignment and
memory-access costs; narrower logical values alone do not prove fewer transfers.

The preview does not resolve every scaling/update sequence or exception rule.
Retrieve the full paper for detailed comparison with an exact FIFO codec.
The related [partial-sum disclosure](2024-li-partial-sum-compression.md) provides
additional technical examples, not evidence that the two documents establish
identical implementations.
