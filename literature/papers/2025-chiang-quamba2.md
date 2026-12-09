# Quamba2: A Robust and Scalable Post-training Quantization Framework for Selective State Space Models

- Citation key: `chiang2025quamba2`.
- Authors: Hung-Yueh Chiang; Chi-Chih Chang; Natalia Frumkin; Kai-Chiang Wu; Mohamed S. Abdelfattah; Diana Marculescu.
- Version: ICML 2025, PMLR 267:10411–10427; inspected arXiv:2503.22879v1.
- Sources: [official proceedings](https://proceedings.mlr.press/v267/chiang25a.html); [primary text](https://arxiv.org/html/2503.22879v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 3–4 and Appendices C–E. Results not reproduced.

## Mechanism and boundary

Supports W8A8, W4A8 and W4A16. Prepared channel sorting/clustering and weight
reordering enable grouped input quantization; B/C use state-group quantization.
Section 3.1 specifies calibrated static scales. Appendix E also quantizes
cached states, reusing prepared group structure and calibrated scales.

Its automatic mixed precision is an evolutionary search over block assignments
(Appendix D), rather than a new decision from current control values during
each execution. Runtime CUDA execution and quantization remain real work.

Compare operand roles, scale preparation, calibration, control dependencies
and actual storage/transfer costs. Differences from an online controller are
specific coverage boundaries, not proof that the latter is novel or better.
GPU prefill/generation measurements do not establish another chip's energy.
