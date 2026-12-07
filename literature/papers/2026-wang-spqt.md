# Practical activation sparsity for quantized LLMs on personal devices

- Citation key: `wang2026spqt`.
- Authors: Rongxiang Wang; Kangyuan Shu; Felix Xiaozhu Lin.
- Publication: arXiv2511.04477v2,2026-11-20; v1 submitted2025.
- Source: [primary v2 full text](https://arxiv.org/html/2511.04477v2).
- Reviewed: 2026-12-07. Focused primary reading, Sections2.3–4.3; not reproduced.

## Mechanism and comparison boundary

SpQt combines activation-aligned quantized weight storage, balanced active-column
GEMV and detection fused into existing producer kernels. It preserves block
formats but changes grouping/layout. Sparse thresholds are calibrated offline;
current active indices are found online. Training-free is not calibration-free.

This is a concrete joint layout/execution/statistics baseline. It targets
single-token memory-bound decoding; batches union active columns and reduce
skippability. Its GPU gains do not establish compute-heavy systolic-array
benefit. Compare physical transactions and producer costs, rather than copying
sparsity percentages or treating software precedent as a finished hardware design.
