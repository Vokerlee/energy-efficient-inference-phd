# FlashNorm: Fast Normalization for Transformers

- Citation key: `graef2024flashnorm`.
- Authors: Nils Graef; Filip Makraduli; Andrew Wasielewski; Matthew Clapp.
- Publication/version: arXiv2407.09577v6,30October2026; first version2024; preprint.
- Source: [primary full text](https://arxiv.org/html/2407.09577v6).
- Reviewed:2026-12-04. Status: **full-text focused reading**, Sections3.1–3.5,7 and AppendixA quantization/dynamic-range discussion; no reproduction.

## Established mechanism

RMSNorm channel weights fold into the following linear operator; the remaining
per-token scalar can be applied after its product. Section3.4 moves normalization
bias through the original linear weight. Section3.5 handles compatible mean
centering via the preceding operator. These are existing graph transformations,
not merely kernel scheduling. Norm cancellation needs every consumer to satisfy
the stated path conditions; epsilon affects its exactness.

## Integer and hardware boundary

The paper separately discusses folded weight ranges, deferred intermediate
range and activation quantization. It leaves systematic quantization evaluation
open. Static trained-gain folding differs from preparing new weights for a live
channel-dependent gain. Reported GPU execution does not price another array's
buffers or energy. A new compression/controller contribution must exceed the
known scalar-deferral and affine identities and compare fused baselines.
