# Fused-Softmax for efficient quantized attention

- Citation key: `wu2026fusedsoftmax`.
- Version: arXiv2611.09225v1, 6 November 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.09225v1).
- Focused reading,13December2026: Sections4.1–4.2, Algorithm1 and abstract; code, benchmarks and later appendices not reproduced.

## Mechanism and comparison boundary

Already freezes a speculative maximum, recovers with an integral-power rescale,
and derives its gate from existing block maxima. Quantized weights feed both
PV and the denominator. The cap is heuristic; safe accumulator range also
depends on sequence length and values. The BF16 bit-pattern proxy precedes
microscaled conversion. This is a strong prior for moving softmax work into
matrix execution, including video diffusion.

The retained-state task must specify its own fixed or adaptive codebook and
underflow behavior. Rescaling accumulated outputs is not automatically fresh
requantization of every earlier weight. No performance transfers to another
matrix interface are inferred.
