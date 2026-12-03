# PlaneZip: Lossless Bit-Plane Compression of Training Activations Offloaded over PCIe

- Citation key: `gu2026planezip`.
- Authors: Zhufan Gu; Qizhe Tang; Yuxin Wang; Xun Zhou; Hui Feng.
- Version: arXiv2610.25033v1,2026-10-18; preprint.
- Source: [primary text](https://arxiv.org/html/2610.25033v1).
- Reviewed:2026-12-04. Focused primary full text: introduction and SectionsIII–IV.

## Mechanism and comparison boundary

The codec selects a block encoding, predicts tensor compressibility from preceding iterations and changes swap/recomputation planning accordingly. Headers, bypasses and variable-size storage matter. Reported system gains are trace-driven; area is an estimate based on prior compressor scaling. This establishes compression-aware planning prior art, rather than measured on-chip inference energy or exact future-quantizer semantics.
