# High-Rate Nested-Lattice Quantized Matrix Multiplication with Small Lookup Tables

- Key: `kaplan2025hierarchicallut`.
- Iris Kaplan; Or Ordentlich. arXiv2505.13164v1,19May2025.
- [Pinned primary text](https://arxiv.org/html/2505.13164v1).
- Read15December2026: Introduction, SectionII/Algorithms1–2 and Lemmas1–2,
  SectionIII equations13–18 and scaling/dither discussion. No implementation
  reproduction or independent proof audit.

## Mechanism

An M-layer lattice representation replaces a large inner-product table with
one q^(2d)-entry table and M² lookups per d-dimensional chunk. Overload
triggers scale retries and a transmitted retry count. One-sided decoding has
a receiver-specific table.

## Comparison boundary

Boundary tie ownership is explicit; a fixed small perturbation is suggested.
Consistent boundaries and hierarchical refinement therefore have direct prior.
Overload bounds and distributional distortion differ from finite-input
receiving-order guarantees. Nearest-lattice encoding, retries, table preparation,
lookup bandwidth, dither corrections and rotations require pricing; table size
alone proves no systolic throughput or energy gain. Native BF16 arithmetic
and full-network quality were not reproduced.
