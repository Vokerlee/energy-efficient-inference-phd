# Method with partial sum compression

- Citation key: `li2024partialsumdisclosure`.
- Inventors: Ling Li; Ali Shafiee Ardestani.
- Document: EP4109341B1, published 2024-07-31; priority 2021-06-23.
- Source: [full description](https://patents.google.com/patent/EP4109341B1/en).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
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
