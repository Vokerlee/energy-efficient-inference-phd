# Progressive Low-Precision Approximation of Tensor Operators on GPUs

- Citation key: `luo2026platensor`.
- Full title suffix: Enabling Greater Trade-Offs between Performance and Accuracy.
- Authors: Fan Luo; Guangli Li; Zhaoyang Hao; Xueying Wang; Xiaobing Feng; Huimin Cui; Jingling Xue.
- Publication: CGO 2026.
- Source: [official conference record and abstract](https://2026.cgo.org/details/cgo-2026-papers/41/Progressive-Low-Precision-Approximation-of-Tensor-Operators-on-GPUs-Enabling-Greater).
- Reviewed: 2026-12-09. **Primary abstract only**: linked preprint inaccessible; full algorithm not inspected.

## Screened mechanism and open comparison

Platensor explores tile-level precision configurations through a rule-based
pass followed by evolutionary search and generates mixed-precision kernels.
The named applications include GEMM, kNN, LLMs and HPL-MxP.

This rules out presenting generic fine-grained GPU precision exploration as
an unoccupied area. The accessible abstract does not establish an autonomous
current-input policy, incremental reuse of completed products, a sound error
certificate or the absence of those mechanisms in the full paper. Those
details remain unknown. Do not equate its word “progressive” with a specific
runtime refinement schedule. Numerical results, implementation and hardware
cost assumptions were not reproduced or verified here.
