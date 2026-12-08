# SIRENA: SparsIty-REpetition aware Nibble-based hardware Accelerator for convolutional neural networks

- Citation key: `medina2025sirena`.
- Authors: Laura Medina; Jose Flich.
- Source: [primary record](https://www.sciencedirect.com/science/article/pii/S1383762125002012).
- Reviewed:2026-12-08. Publisher-indexed abstract and technical snippets; direct full-page access failed. Journal of Systems Architecture168,103529, November2025; DOI10.1016/j.sysarc.2025.103529.

## Mechanism and comparison boundary

Splits INT8 operands into two four-bit nibbles to expose repetition and remove redundant operations. Publisher descriptions report an accelerator combining repetition and sparsity while retaining the quantized computation. Technical snippets describe two nibble streams and parallel4x8 multipliers.

This is a recent hardware comparator for precision-dependent repetition below whole-value equality. Its small-multiplier datapath differs from omitting a complete fixed-width matrix-vector product. Detector, nibble dispatch, sign reconstruction and output costs require comparison; full implementation details were not verified here. Reported power and arithmetic reductions on quantized CNNs do not establish energy savings for modern generative decoders or an unchanged systolic interface.
