# Convolution and matrix algorithms

[Core and other topics](../../README.md)

**How does the lowering affect what must be carried through the matrix operation?**

Compare equivalent spatial outputs across direct, im2col and Winograd mappings, including transform and reconstruction requirements.

Each title opens the PDF. The source contains the assumptions, derivation and scope.
Report links point to specific cases and comparisons. A related measurement alone cannot establish a general claim.

| Note | Source | Basis and supporting material |
|---|---|---|
| [Causal precision credit at a spatial matrix-to-vector boundary](spatial-channel-precision-credit-20261218.pdf) | [TeX](spatial-channel-precision-credit-20261218.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-spatial-precision-credit/README.md) |
| [Convolution error correlations: spatial reuse, crop information and acquisition price](convolution-correlations-boundaries-and-acquisition-price-20261215.pdf) | [TeX](convolution-correlations-boundaries-and-acquisition-price-20261215.tex) | Proof · bibliography |
| [Convolution lowers to different feed and retirement demands](convolution-lowering-feed-retirement-and-receiver-20261216.pdf) | [TeX](convolution-lowering-feed-retirement-and-receiver-20261216.tex) | Analysis · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-12-04-winograd-reduction-and-output-cost.md) · [record 2](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-05-finite-window-feeder) · [record 3](https://github.com/Vokerlee/tensor-inference-experiments/tree/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-16-lowbit-convolution-vector-contract) |
| [Exact affine recoding of integer Winograd products: sufficient bounds for FP32 arithmetic](exact-affine-winograd.pdf) | [TeX](exact-affine-winograd.tex) | Proof · bibliography |
| [Exact INT8-Digit Winograd Reconstruction with INT32 Intermediates](integer-winograd-reconstruction.pdf) | [TeX](integer-winograd-reconstruction.tex) | Proof · bibliography |
| [Joint activation-code cells for two temporal convolution lowerings](joint-code-cells-for-two-convolution-lowerings-20261218.pdf) | [TeX](joint-code-cells-for-two-convolution-lowerings-20261218.tex) | Analysis |
| [Observation state of rounded filters: arithmetic and input alphabets](rounded-filter-observation-state-and-input-alphabets-20261214.pdf) | [TeX](rounded-filter-observation-state-and-input-alphabets-20261214.tex) | Proof · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-12-14-binary-filter-observer.md) · [record 2](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-12-14-filter-interval-observer.md) |
| [Spatial basis transport through global affine normalization](spatial-affine-transport.pdf) | [TeX](spatial-affine-transport.tex) | Proof · bibliography |
| [Spatially coherent errors through a nonlinearity and a signed filter](spatial-coherence-through-nonlinearity-20261211.pdf) | [TeX](spatial-coherence-through-nonlinearity-20261211.tex) | Proof · bibliography · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-11-23-spatial-feedback.md) · [record 2](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/2026-11-23-decoder-feedback.md) |
| [Square-only observation bounds and a served-kernel reference](square-only-observation-and-served-kernels-20261211.pdf) | [TeX](square-only-observation-and-served-kernels-20261211.tex) | Analysis · bibliography |
| [The coefficient ring changes the cost of exact convolution lowerings](coefficient-ring-and-convolution-lowering-rank-20261217.pdf) | [TeX](coefficient-ring-and-convolution-lowering-rank-20261217.tex) | Proof · bibliography |
| [Uniform receiving-error bounds and the deadline of a wide fallback](uniform-convolution-admission-and-fallback-deadlines-20261218.pdf) | [TeX](uniform-convolution-admission-and-fallback-deadlines-20261218.tex) | Analysis |
| [Where to code a Winograd return before a normalized vector consumer](winograd-return-cut-certification-20261218.pdf) | [TeX](winograd-return-cut-certification-20261218.tex) | Analysis · [record 1](https://github.com/Vokerlee/tensor-inference-experiments/blob/abd13bb60fe1faee67c86fadc3cce93d54a09823/reports/statistics/2026-12-18-ltx-return-cut/README.md) |
| [Winograd axis selection and the cost of the output path](winograd-output-work.pdf) | [TeX](winograd-output-work.tex) | Analysis · bibliography |
