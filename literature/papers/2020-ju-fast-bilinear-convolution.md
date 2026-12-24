# Derivation and Analysis of Fast Bilinear Algorithms for Convolution

- Citation key `ju2020fastbilinear`.
- Caleb Ju and Edgar Solomonik. [Author manuscript](https://arxiv.org/abs/1910.13367v2), revised 2 July 2020.
- Reading scope. [Full text](https://arxiv.org/pdf/1910.13367v2), the rank discussion around Theorem 3.2, Vandermonde construction, Section 8 cost comparison and statement of Theorem 9.1.

## What transfers

The classical product rank of filtering is an arithmetic baseline. The authors distinguish bilinear rank, linear transformation work and error propagation. Their rank and evaluation framework is the starting point for the [shared filter grid](../../notes/core/window-dependent-quantization-and-minimal-filtering.tex).

## Boundary for a device claim

A scalar term in a rational decomposition need not enter a narrow matrix port in a single issue. An integer range constraint on each side and a rule for carrying digits are additional assumptions. The [width result](../../notes/core/exact-filtering-at-a-fixed-operand-width.tex) prices those constraints for separately reconstructed products.
