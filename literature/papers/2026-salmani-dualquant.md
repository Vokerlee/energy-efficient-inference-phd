# DualQuant: Dual-scale Calibration-free Weight-and-Activation Quantization for LLMs

- Citation key: `salmani2026dualquant`.
- Authors: Mahsa Salmani; Sayeh Sharify; Hesham Mostafa.
- Version: arXiv:2610.13767v1, 9 October 2026; preprint.
- Sources: [record](https://arxiv.org/abs/2610.13767); [primary text](https://arxiv.org/html/2610.13767v1).
- Reviewed: 2026-12-11. Focused reading: Sections 4.1–4.4, 5.2 and Appendix C's stated assumptions; convergence proof and deployment not independently verified.

## Mechanism and comparison boundary

Optimizes dual row/column scales from static weights without activation
calibration. The resulting column scales rescale live activations before
ordinary format-native dynamic quantization. They are prepared independently
per layer; runtime activation-range scales are still required.

Calibration-free weight-derived activation rescaling is therefore direct
prior. Independent rescalings can change a shared source's codes, so their
conversion, metadata and fanout costs matter. Combining the multiply with
a quantization kernel removes a separate launch, not its arithmetic.
Reported packed GPU execution does not price the target systolic datapath.
No universal output-error guarantee is inferred from weight reconstruction
or the stated convergence argument.
