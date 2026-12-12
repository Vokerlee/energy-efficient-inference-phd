# Inner Product Aware Quantization: Provably Fast, Accurate, and Adaptive Algorithms

- Citation key: `white2026innerproduct`.
- Authors: Nathan White; Krish Singal.
- Version: arXiv2606.00289v2,29November2026; arXiv record identifies NeurIPS2026. Version1 has narrower evaluation.
- Source: [primary paper](https://arxiv.org/html/2606.00289v2).
- Reviewed: 2026-12-12; focused Sections1.1–3,4.5,limitations and AppendixG. Full appendix proofs and code not reproduced.

## Mechanism and comparison boundary

Optimizes quantization levels for worst-case or distribution-averaged
inner-product variance. Standard unbiased independent stochastic rounding is
optimal for the stated worst-direction distribution problem; that is not
pointwise optimality for every input or deterministic rounding.

Average directional variance becomes weighted marginal variance using input
second moments. Fast level-selection algorithms exploit one-dimensional
clustering structure. Generic output-aware variance optimization is therefore
established prior, with construction cost distinct from runtime conversion.

The v2 LLM experiment estimates input moments from reference-model sequences,
prepares weight codebooks, uses nearest rounding, and decodes weights before
evaluation. It does not demonstrate a lightweight autonomous activation policy
or the stochastic theorem under that deterministic deployment. Optimality for
this variance criterion does not settle finite RNE error, observed tails or
hardware energy.
