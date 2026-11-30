# DPRed: Making Typical Activation and Weight Values Matter In Deep Learning Computing

- Citation key: `delmas2018dpred`.
- Authors: Alberto Delmás Lascorz; Sayeh Sharify; Patrick Judd; Kevin Siu; Milos Nikolic; Andreas Moshovos.
- Publication: arXiv:1804.06732v3, 2018-12-17.
- Source: [paper](https://arxiv.org/abs/1804.06732v3); [reviewed full text](https://arxiv.org/html/1804.06732v3).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§3–5.3, especially §4 detector, containers and decompression.

## Contribution and relevance

DPRed detects required activation width with bitwise OR trees and leading-one
logic. Its example groups 16 values, adds a 4-bit width prefix and a 16-bit
nonzero mask, and aligns containers to the memory interface. Weights are
prepared offline; activation detection runs in hardware at producer output.
Parallel decoders reconstruct full-width values for local banks. Bit-serial
DStripes/TARTAN execution also exploits variable effective precision.

## Comparison boundary

Dynamic hardware detection, sparsity-aware packing and communication reduction
are prior art. Narrowing existing fixed-point values differs from selecting a
lossy BF16-to-INT quantizer. The evaluated low-bit cutoff uses profiling, and
bit-serial throughput does not transfer to a fixed-width matrix interface.

Compressed storage, local reconstructed formats and computation width are
separate boundaries. Group/interface padding, decoding throughput and random
access support matter even when encoded bits decrease. The published hardware
and model results were not reproduced here.
