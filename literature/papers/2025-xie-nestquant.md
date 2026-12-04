# NestQuant: Post-Training Integer-Nesting Quantization for On-Device DNN

- Citation key: `xie2025nestquant`.
- Authors: Jianhang Xie; Chuntao Ding; Xiaqing Li; Shenyuan Ren; Yidong Li; Zhichao Lu.
- Version: arXiv2506.17870v1,2025-06-22; accepted IEEE Transactions on Mobile Computing manuscript, DOI10.1109/TMC.2025.3582583.
- Source: [versioned primary text](https://arxiv.org/html/2506.17870v1).
- Code: [authors' repository](https://github.com/jianhayes/NESTQUANT).
- Reviewed:2026-12-04. Focused primary full text: SectionsIII-B3 andIII-C, Algorithm1, andTablesVI–VII.

## Mechanism and comparison boundary

Post-training Hessian-based rounding constructs nested weight representations. Lower residual fields gain an extra bit to preserve full-width reconstruction; model switching pages residual fields in or out. The evaluated precision changes concern weights, while listed activation precision remains INT8 in the nesting comparisons.

Thus compact precision switching, residual correction and an extra reconstruction bit are established precedents. They do not alone establish novelty for activation storage. This paper does not supply an input-driven source-error controller or a proof preserving independently rounded current-input activation grids after storage. Its selected weight nesting combinations and scale relationships differ from that contract. No experiments were reproduced, and switching/storage estimates are not on-chip systolic energy measurements.
