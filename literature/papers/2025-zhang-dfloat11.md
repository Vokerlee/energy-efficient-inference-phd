# 70% Size, 100% Accuracy: Lossless LLM Compression for Efficient GPU Inference via Dynamic-Length Float (DFloat11)

- Citation key: `zhang2025dfloat11`.
- Authors: Tianyi Zhang; Mohsen Hariri; Shaochen Zhong; Vipin Chaudhary; Yang Sui; Xia Hu; Anshumali Shrivastava.
- Publication/version: arXiv:2504.11651v3, 1 January 2026; initial submission 15 April 2025.
- Source: [primary text](https://arxiv.org/html/2504.11651v3).
- Reviewed: 2026-12-09. Focused primary reading: Sections 2.2–2.3.3 and selected Table 3 context; CUDA code and reported model outputs not reproduced.

## Mechanism and comparison boundary

Compresses BF16 weight exponents with a prepared Huffman code while retaining sign and mantissa. Hierarchical lookup tables and explicit gap/output-position metadata support parallel GPU decoding. A two-phase decoder counts outputs and then reconstructs values; block-level decompression materializes BF16 weights for matrix computation.

Lossless BF16 storage around eleven average bits is thus an implemented comparator, not an unexplored numerical format. The inspected path prepares weight statistics, rather than computing a new activation codebook per inference cell. Lossless reconstruction supports raw consumers as well as future quantizers. Its decoding, indexes and temporary buffer costs must be retained when comparing a fixed query-preserving window. Published GPU results do not establish on-chip bank rates or another device’s energy. No implementation was reproduced.
