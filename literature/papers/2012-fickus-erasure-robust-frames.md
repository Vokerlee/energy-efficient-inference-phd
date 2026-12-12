# Numerically erasure-robust frames

- Citation key: `fickus2012nerf`.
- Authors: Matthew Fickus; Dustin G. Mixon.
- Version: arXiv1202.4525v1, 21 February 2012.
- Source: [versioned primary text](https://arxiv.org/pdf/1202.4525v1).
- Reading: Introduction, Definition 1 and Section 2.1, reviewed 2026-12-12; not independently reproduced.

## Established result

Stable reconstruction requires more than invertibility. The paper defines
numerically erasure-robust frames by a condition-number bound for EVERY
surviving subcollection of a prescribed size. Its random-frame construction
has explicit dimension, erasure and conditioning assumptions. Learned network
weights are not automatically samples from that construction.

## Use and boundary

For a receiving matrix W, output-row subsets correspond to the paper's
subcollections after transposition. This provides a classical comparison for
studying groups of output panels that share one activation representation.
A condition number alone does not give an absolute lower singular bound;
normalization and scale must also be specified.

Multiple quantized source copies, fixed code grids, routing and generation
costs are separate questions. The source does not establish a neural activation
controller, finite hardware certificate or energy benefit. Positive numerical
singular values remain diagnostics without a verified enclosure.
