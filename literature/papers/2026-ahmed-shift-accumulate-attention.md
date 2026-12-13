# Shift-Accumulate Attention: Multiplier-Free Query–Key Products for Transformer Decoding

- Citation key: `ahmed2026shiftattention`.
- Version: arXiv2609.09208v1,5September2026; preprint.
- Source: [primary text](https://arxiv.org/html/2609.09208v1).
- Focused review,13December2026: SectionsII.B–II.F andIII.A–III.B; kernels, disassembly and experiments not reproduced.

## Mechanism and comparison boundary

Uses signed power-of-two key codes and integer shift/sign accumulation,
with sufficient headroom for exactness relative to quantized operands. It also
uses an integer-max shift-based softmax. Its ISA analysis distinguishes scalar
shift-add lowering from a proposed packed shift-dot operation.

This is prior for separating arithmetic savings from instruction-interface
cost. Projected packed-operation throughput is an idealized model, not measured
hardware. Decoding kernels, integer-range conditions and per-token scale
bookkeeping do not establish energy savings or native INT support on a different
fixed systolic interface. Exact quantized arithmetic remains different from
accuracy relative to original operands.
