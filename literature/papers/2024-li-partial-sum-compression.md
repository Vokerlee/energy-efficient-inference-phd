# Method with partial sum compression

- Citation key: `li2024partialsumdisclosure`.
- Inventors: Ling Li; Ali Shafiee Ardestani.
- Document: EP4109341B1, published 2024-07-31; priority 2021-06-23.
- Source: [full description](https://patents.google.com/patent/EP4109341B1/en).
- Reviewed: 2026-12-04; refreshed 2026-12-07. Status: **full-text focused reading**.
- Reading focus: Figures 1A–1L, integer scaling, custom partial-sum encodings and examples.
- Evidence type: patent disclosure, not a reproduced silicon result.

## What it establishes

Describes compressing quantized-convolution partial sums before cache storage
and later combination. Custom exponent/mantissa representations exploit the
observed partial-sum range; alternatives include fixed-width clipping and
retaining selected significant bits. Examples explicitly discard low bits.

## Relevance to our goals

A direct precedent for locating compression on the matrix-output return path.
Integer operands, narrower partial sums and reduced return-path bandwidth
are already connected in this disclosure.

## Limits and transfer conditions

Lossy clipping/significance examples do not establish preservation of every
FP32 feedback bit. Conversely, lossless fallback alone would not demonstrate
a new useful architecture. Compare scale handling, update order, exception
policy and charged cache accesses. This technical review neither interprets
legal scope nor treats publication as proof of implemented energy savings.

## FP16/BF16 controls are explicitly disclosed

Focused refresh of Figures 1C/1D and the encoding description confirms both
FP16 and BF16 alternatives. The FP16 example scales integer products with
activation/weight scales before conversion and FP16 accumulation; another
path accumulates integers and then scales/encodes them. Thus 16-bit return
compression or scaling before FP16 conversion is not a new contribution.

Separate those sequences from FP32 per-K updates with only nonterminal stored
states rounded to FP16. Neither path establishes the other's bits, range,
quality or energy. A conservative early scale still requires a concrete
metadata/old-state service comparison; this disclosure alone neither proves
nor rules out its useful implementation. No legal scope is inferred.
