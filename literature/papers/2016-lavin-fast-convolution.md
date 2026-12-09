# Fast Algorithms for Convolutional Neural Networks

- Citation key: `lavin2016fastconv`.
- Authors: Lavin, Andrew; Gray, Scott.
- Publication: CVPR, 2016.
- Source: [paper](https://arxiv.org/abs/1509.09308v2); [full text reviewed](https://arxiv.org/pdf/1509.09308v2).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Winograd transforms, operation costs, and GPU evaluation.
- Evidence: Convolution algorithm and implementation benchmarks.

## What it establishes

Uses small-tile Winograd filtering to reduce multiplication counts while introducing input/filter/output transforms.

## Relevance to our goals

An alternative convolution baseline when comparing lowering and matrix computation.

## Limits and transfer conditions

Transform cost, shape restrictions, and numerical behavior must be included. Historical GPU speedups do not determine current hardware energy.

## Focused revisit: transform width and arithmetic contract, 2026-12-09

Primary Section4.1, equations5–7, gives four input forms, each combining two
source values; the transformed kernel contains half-scaled three-tap sums.
Equations10–13 accumulate channels before the inverse. Multiplication count
therefore omits separate questions of operand width, scale sharing, inverse
storage and the declared finite accumulation order.

Section2 places approximate/quantized variants outside this paper's scope.
That does not establish a current literature gap: compare the explicit live
activation ranges in [Pan2025](2025-pan-group-quantized-winograd.md) and the
changed processing elements/corrections in [FFIP](2024-pogue-ffip.md).
The classical real-algebra identities alone do not guarantee same-format
integer representability or bitwise equality after reassociation. No new
hardware or quality result is reproduced by this reading.
