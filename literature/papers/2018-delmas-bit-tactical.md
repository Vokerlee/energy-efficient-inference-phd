# Bit-Tactical: Exploiting Ineffectual Computations in Convolutional Neural Networks: Which, Why, and How

- Citation key: `delmas2018bittactical`.
- Authors: Alberto Delmas Lascorz; Patrick Judd; Dylan Malone Stuart; Zissis Poulos; Mostafa Mahmoud; Sayeh Sharify; Milos Nikolic; Andreas Moshovos.
- Publication: arXiv preprint, 2018; pinned `1803.03688v1`.
- Source: [paper](https://arxiv.org/abs/1803.03688v1); [full text](https://arxiv.org/html/1803.03688v1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections 4–7, particularly 5.2.1, 5.3 and 6. This record describes the pinned preprint, not the differently titled ASPLOS2019 version.

## Mechanism and relevance

Prepared weight schedules use bounded lookahead/lookaside movement and small
multiplexers. At runtime, TCLp trims unnecessary activation precision within
concurrently processed groups; TCLe instead exploits effectual activation bits.
Activation buffers and metadata keep promoted weights paired with their inputs.

Joint sparsity, precision and communication reduction is therefore established
hardware prior art. A larger lookahead can remove more weight work while
worsening activation-group synchronization: the slowest member governs progress.

## Transfer limits

Live trimming operates on existing fixed-point values; it does not establish a
general floating-activation range/outlier policy. The backend is bit serial,
rather than an unchanged fixed-width matrix engine. Evaluation combines
cycle simulation, 65nm post-layout activity and modeled SRAM/eDRAM; reported
improvements are not measurements of our target hardware or modern workloads.
