# Let the Gate Decide: Per-Lookup Precision for Quantized Conditional Memory in LLMs

- Citation key: `chen2026gaterq`.
- Authors: Tianqi Chen; Xunchao Li; Linchuan Xie; Guanghua Yu; Jianchen Zhu; Peisong Wang; Jian Cheng.
- Version: arXiv:2610.35985v1, 26 October 2026.
- Source: [primary text](https://arxiv.org/html/2610.35985v1).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 2–4 and Appendix E; performance not reproduced.

## Mechanism and boundary

GateRQ stores conditional-memory rows as residual code ladders. It computes
current gates from the first level, ranks lookup importance, and reads deeper
levels selectively under a mean read budget. Thus obtaining a cheap control
signal before deciding precision is already a concrete runtime mechanism.

Its importance proxy assumes approximately unchanged gates and uncorrelated,
isotropic lookup errors; it is not a deterministic task-error certificate.
Prepared row/head gains and current gates have different availability.
Appendix E distinguishes logical code rates, scales and physical transfers.

The inspected mechanism refines retrieved memory rather than choosing a dense
projection's operand format. Recurrence, altered controls, nonlinearities and
gated normalization require a separate comparison. That distinction alone
does not establish novelty or a useful hardware policy.
