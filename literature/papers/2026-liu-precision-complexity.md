# Precision Complexity of Algebraic Computation: From Border Rank to Quantization and Dropout

- Citation key `liu2026precisioncomplexity`.
- Minhao Liu. [Preprint](https://arxiv.org/abs/2612.21447v1), 14 December 2026.
- Reading scope. Abstract, [filtering comparison](https://arxiv.org/pdf/2612.21447v1#page=16) and [supplement S8.2](https://arxiv.org/pdf/2612.21447v1#page=49). The full proof of the general precision region was outside this check.

## Relevant comparison

The paper treats bit allocation and formula choice jointly. Its one-dimensional Winograd examples vary interpolation points at two and four outputs with a three-tap filter. Quantization in that test is applied to completed products. Rank alone does not determine the cost of precision.

## What is different here

The [integer operand calculation](../../notes/core/exact-filtering-at-a-fixed-operand-width.tex) requires exact equality on a finite box. The two operand ports are constrained before each product. The price counts narrow couplings needed to reconstruct each wide product. Neither a claim to have originated precision-aware formula selection nor a claim about all finite-precision algorithms follows.
