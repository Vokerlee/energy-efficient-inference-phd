# SaturQ: Saturation-Aware Mixed-Precision Quantization

- Citation key: `hill2026saturq`.
- Authors: Joshua Hill.
- Source: [primary text](https://arxiv.org/html/2607.12266v2); [record](https://arxiv.org/abs/2607.12266v2).
- Version: arXiv:2607.12266v2, 20 November 2026; author preprint.
- Reviewed: 2026-12-02. Status: **primary full-text focused reading**.
- Reading focus: Sections 2–3, 4.4 and 6; serving results inspected but not reproduced.

## Findings, relevance and limits

Models configuration damage as a saturating function of summed unit parameters. Calibration-path gradient attributions recover parameters; a linear program assigns formats under a memory constraint. Reported prediction comparisons favor this nonlinear model over additive sensitivity and fitted search surrogates. Section 6 distinguishes activation-related saturation from weight-only behavior and notes limits of effective bits as a speed proxy.

This is relevant prior art for automatic precision selection and interaction-aware error budgets. It does not provide an autonomous current-tensor hardware observer: parameters are fitted through calibration and allocations prepared before serving. Its scalar saturation law is a model under stated assumptions, not a universal rule for arbitrary DAG perturbations. Test local error prediction separately from final quality; do not infer convolution energy from effective bits or LLM serving throughput. Results were not reproduced.
