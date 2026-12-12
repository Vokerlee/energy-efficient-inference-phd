# Quantization Error Propagation: Revisiting Layer-Wise Post-Training Quantization

- Citation key: `arai2025qep`.
- Authors: Yamato Arai; Yuma Ichikawa.
- Publication: NeurIPS 2025; inspected arXiv2504.09629v3, 13 January 2026.
- Sources: [versioned primary text](https://arxiv.org/html/2504.09629v3), [official proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/df2034a516cbd617a96492cc476276c9-Abstract-Conference.html).
- Reading: Sections 5.1–5.3 and Appendix B.3–B.4, refreshed 2026-12-12; implementation not reproduced.

## Mechanism and comparison boundary

QEP prepares weight corrections from teacher and quantized calibration inputs,
then reuses layer-wise PTQ solvers. A strength parameter trades correction
against calibration overfitting and preparation work. This is established
cross-layer error compensation, rather than a runtime activation controller.

Its broad error-dominance claim must be read with
[Guo's analyzed limitations](2026-guo-inherited-quantization-compensation.md).
A monotone upper bound does not imply monotone realized output error.

Appendix B.4 connects scalar correction strength and isotropic ridge through
a weighted trace. That parameter connection must not be used as an identity
of matrix updates or quantized minimizers without checking the actual metric.
Preparation products, inverse Grams and calibration access are paid operations;
these are not permissible uncharged runtime observations for our hardware.
