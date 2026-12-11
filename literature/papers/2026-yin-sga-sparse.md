# SGA-Sparse: Training Native SwiGLU Gates for Activation-Sparse and Low-Bit LLMs

- Citation key: `yin2026sgasparse`.
- Authors: Ruokai Yin; Steven Li.
- Version: arXiv:2611.11223v1, submitted 8 November 2026; preprint.
- Sources: [record](https://arxiv.org/abs/2611.11223); [primary text](https://arxiv.org/html/2611.11223v1).
- Reviewed: 2026-12-11. Focused reading: Sections 3–5.3; training, artifacts and measurements not reproduced.

## Mechanism and comparison boundary

One dense branch supplies top-k routing for the other branch and down
projection. Sparsity-aware training updates the full model without adding
router parameters. The reported preferred routing signal changes after
training. Continued and joint QAT address degradation from subsequent
weight quantization.

Section 5.3 defines equivalent bit-width by per-token weight traffic; it is
not a MAC width or whole-system energy measurement. Current-input selection,
joint sparsity/quantization and native-branch routing already have prior art.
Compare live numerical budgets, aligned multirow tile decisions and total
observation/storage costs separately. Frozen-model signal rankings cannot
establish what training could achieve, or transfer directly to spatial GLU.
