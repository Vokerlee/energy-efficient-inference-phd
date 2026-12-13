# Asymptotically Scale-invariant Multi-resolution Quantization

- Citation key: `li2020scaleinvariantmrq`.
- Author: Cheuk Ting Li.
- Version: arXiv2006.01949v1, 2 June 2020; extended manuscript.
- Source: [primary PDF](https://arxiv.org/pdf/2006.01949v1).
- Reviewed: 13 December 2026; introduction, SectionII Definitions1–2, SectionIII Proposition7 statement/proof, SectionIV Theorem8 statement. Remaining construction/proofs and implementations not audited or reproduced.

## Existing apparatus

An MRQ satisfies `Q_coarse(Q_fine(x)) = Q_coarse(x)`. The manuscript studies reconstruction maps, cell-size distributions and an asymptotic rate/error tradeoff. Its binary example is a centered mid-rise mapping; the proposed smooth scale behavior uses nonuniform cells. Generic successive refinement and composition-compatible quantization are therefore established directions.

## Comparison boundary

Nearest-grid distance monotonicity is weaker than this exact reconstruction-map composition. Nested zero-centered lattices with independent RNE do not automatically satisfy the MRQ identity. Finite native alphabets, dynamic block scale ownership, clipping, midpoint rules and retained source information require explicit contracts.

The asymptotic long-interval average-error results do not alone bound a fixed current neural block or establish integer-GEMM compatibility. Nonuniform reconstruction needs a suitable decoder; its hardware costs are not supplied by an abstract MRQ map. This source prevents claiming scale-compatible requantization or multiresolution analysis itself as new.
