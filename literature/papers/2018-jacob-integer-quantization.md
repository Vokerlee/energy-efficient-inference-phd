# Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference

- Authors: Benoit Jacob, Skirmantas Kligys, Bo Chen, Menglong Zhu, Matthew Tang,
  Andrew Howard, Hartwig Adam and Dmitry Kalenichenko.
- Citation key: `jacob2018integerquantization`.
- CVPR 2018; inspected version: arXiv:1712.05877v1, 15 December 2017.
- [Primary text](https://arxiv.org/html/1712.05877v1).
- Focused reading, 21 December 2026: Sections 2.1–2.3, equations (1), (7)–(9).
  No reproduction or audit of training and benchmark results.

## Relevant result

The format uses a positive scale and an integer zero point. Expanding
matrix products separates zero-point corrections into operand sums and
leaves the principal integer multiply-accumulate unchanged. This is a
baseline for claims that recentering avoids an additional large product.

## Comparison boundary

An arbitrary real origin is more general than the paper's integer zero point.
The reviewed sections do not establish our joint multi-reader state minimum
or causal publication conditions. Use the same format, arithmetic contract
and observation availability when comparing implementations.
