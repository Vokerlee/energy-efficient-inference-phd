# Activation Residual Hessian Quantization for Low-Bit Large Language Model Inference

- Citation key: `wang2026arhq`.
- Authors: YiFeng Wang; Zhun Sun; Hakaze Cho; Linlin Wang; Keisuke Sakaguchi.
- Version: Findings of IJCNLP-AACL2026,2613–2627, November2026.
- Source: [primary paper](https://aclanthology.org/2026.findings-aacl.134.pdf).
- Reviewed: 2026-12-12.

Focused primary reading: final Section3/Algorithm1, with Section4.1 setup; earlier arXiv2605.00140v1 Sections2–3 checked separately. Final authorship and title follow ACL metadata. Evaluation and implementation were not reproduced.

## Mechanism and comparison boundary

Calibration residuals from the deployed activation quantizer define an input-side second-moment metric. Weighted truncated SVD selects a high-precision low-rank weight branch; the remaining weights are quantized. Regularization changes the metric, and the low-rank side path adds runtime work. This objective isolates activation-error propagation rather than solving the entire coupled quantization loss.

Residual-aware subspace selection is prior. The weighting is prepared from calibration data, while activations are quantized online; these are distinct stages. A weight-only fixed-direction runtime controller requires its own comparison and costs. Neither that distinction nor a hardware implementation alone establishes novelty. Use the final paper rather than silently importing the narrower draft's author list or evaluation scope.
