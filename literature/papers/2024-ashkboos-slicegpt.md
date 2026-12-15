# SliceGPT: Compress Large Language Models by Deleting Rows and Columns

- Citation key: `ashkboos2024slicegpt`.
- Authors: Saleh Ashkboos; Maximilian L. Croci; Marcelo Gennari do Nascimento; Torsten Hoefler; James Hensman.
- Publication: ICLR 2024; reviewed arXiv v2, 9 February 2024.
- Source: [primary text](https://arxiv.org/html/2401.15024v2).
- Reviewed: 2026-12-15. **Focused primary reading:** Sections 2.1 and 3.1–3.3, equations 1–8 and Theorem 1. Slicing experiments, appendices and code were not audited or reproduced.

## Relevant established mechanism

RMS normalization commutes with orthogonal changes of basis. Compatible input/output weights absorb a common rotation. LayerNorm centering and learned affine terms are moved into adjacent operations. Different rotations between blocks require an additional residual-path transformation. Their PCA preparation uses calibration data.

## Implications and transfer limits

Graph equivalence and moving centering into weights are established controls, rather than a new research contribution. The extra residual transformation has an execution cost. Exact-real rewrites do not imply bitwise equality after finite rounding or quantization. Preserve epsilon, affine parameters and every branch when comparing implementations. Calibration-selected rotations differ from an autonomous current-input precision decision. No target-chip energy, native arithmetic or task-quality result was reproduced here.
