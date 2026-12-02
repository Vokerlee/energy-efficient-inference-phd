# DynamicPTQ: Mitigating Activation Quantization Collapse via Residual-Stream Dynamics

- Citation key: `zhao2026dynamicptq`.
- Authors: Zimo Zhao; Maolin Wang; Bowen Yu; Bowen Liu; Xiao Han; Xiangyu Zhao.
- Publication: arXiv:2606.12487v1, 2026; preprint.
- Primary source: [versioned full text](https://arxiv.org/html/2606.12487v1).
- Reviewed: 2026-12-02. Focused reading: Sections 3.1–3.3, Algorithm 1 and Section 4.2; no reproduction.

## Mechanism and comparison boundary

Residual jump and historical-information statistics motivate higher activation precision at selected depth boundaries. The reported dense-model recipe assigns eight bits to the first three and final layers; others retain four bits. Layer selection and transformation/quantization preparation use calibration, while activation ranges remain per-token.

This separates varying activation values from an online width decision: the reported layer-width set is prepared. Cross-layer residual preservation is relevant, but this recipe does not by itself establish a calibration-free current-block controller, lightweight hardware statistics or behavior in generative convolutions.
