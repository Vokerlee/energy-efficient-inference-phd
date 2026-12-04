# Lossless Hardware Compression for Deep Neural Networks

- Citation key: `subramanian2025lhc`.
- Inventors: Suvinay Subramanian; Pratik M. Marolia.
- Document: published technical disclosure, US20250293703A1, 2025-09-18; priority 2024-03-18.
- Source: [full description](https://patents.google.com/patent/US20250293703A1/en).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Overview, Figures 3–7 and compression/decompression descriptions.
- Evidence type: patent disclosure, not a peer-reviewed hardware evaluation.

## What it establishes

Describes lossless tensor coding with an exponent dictionary, preserved sign
and mantissa bits, and explicit uncoded exponents for exceptions. Fixed-size
microblocks and indexes support partial access; decoding may sit on the DMA
or memory load path. Activations and gradients are included alongside weights.

## Relevance to our goals

Direct technical precedent for transparent hardware floating-point compression,
exception handling and access-granularity metadata. These broad ideas cannot
be treated as unexplored merely because arithmetic stays unchanged.

## Limits and transfer conditions

This does not supply a reproduced accumulator-feedback implementation, silicon
energy or a cycle cost for our candidate. Dictionary coding differs from
exact integer-grid admission. Novelty requires comparing specific semantics,
update protocol, layout and costs. This review assesses technical content;
it makes no determination about patent validity, infringement or legal scope.
