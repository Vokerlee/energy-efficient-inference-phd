# QUQ: Quadruplet Uniform Quantization for Efficient Vision Transformer Inference

- Citation key: `geng2024quq`.
- Authors: Xinkuang Geng; Siting Liu; Leibo Liu; Jie Han; Honglan Jiang.
- Version/publication: DAC 2024; DOI10.1145/3649329.3656516; six-page author-hosted paper.
- Source: [primary full text](https://www.ece.ualberta.ca/~jhan8/publications/1528_Camera_Ready_Paper.pdf).
- Reviewed: 2026-12-06. Status: **full-text focused reading**.
- Reading focus: Sections 3.2–3.3, Algorithms 1–2 and Sections 4.1–4.2.

## Mechanism and comparison boundary

QUQ divides positive/negative values into fine and coarse ranges, with modes
that merge encoding space where appropriate. Scale ratios are constrained to
powers of two. Progressive relaxation selects parameters from calibration
extrema and quantiles; this is distinct from a cheap current-row parameter
controller. Applying the resulting format to runtime activations should not be
confused with selecting all its parameters online.

QUB decoding produces a signed multiplier input and a shift count. Dedicated
decoders, configuration registers and product shifting support a PE array and
the surrounding non-GEMM operations. The format is therefore an important
fixed-length alternative to explicit sparse exceptional-value metadata.

Compare a proposed live activation format against this existing signedness,
piecewise scaling and hardware support. Neither signedness reconstruction nor
shifting a product is new. Any online variant must price live range/quantile
statistics, configuration delivery, product shifts and wider accumulation;
its output accuracy cannot be inferred from quantizer MSE. The paper's
hardware evaluation does not establish costs for our memory/array interface.
