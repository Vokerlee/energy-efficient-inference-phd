# GaugeQuant: Online Learning of Quantization-Optimal Bases from LLM Symmetries

- Citation key: `bento2026gaugequant`.
- Authors: Miguel P. Bento; João F. Seabra.
- Version: arXiv:2607.20757v3, 4 November 2026; NeurReps workshop acceptance stated in the arXiv record.
- Source: [primary text](https://arxiv.org/html/2607.20757v3).
- Reviewed: 2026-12-12, full-text focused reading: Sections 3.1–4 and the opening experimental protocol; unreproduced. Version 2 was inspected first, then checked against current version 3.

## Mechanism and comparison boundary

Learns quantization-friendly rotations during continued training using a
stop-gradient activation objective. Its exact full-precision symmetries do
not generally preserve the quantized network. The MLP rotation retains
inference work; it is not entirely absorbed into weights.

Here online refers to learning during training, not autonomous hardware
selection from each live inference tile. This is relevant prior for using
representation symmetries to reduce outliers. It differs from preserving an
already fixed family of quantized operators under reciprocal scale changes.
Neither distinction establishes novelty. Training, code, finite equivalence,
hardware cost and downstream quality were not independently reproduced.
