# LAMP: Look-Ahead Mixed-Precision Inference of Large Language Models

- Citation key: `budzinskiy2026lamp`.
- Authors: Stanislav Budzinskiy; Marian Gloser; Tolunay Yilmaz; Ying Hong Tham; Yuanyi Lin; Wenyi Fang; Fan Wu; Philipp Petersen.
- Reviewed version: arXiv:2601.21623v1.
- Source: [primary text](https://arxiv.org/html/2601.21623v1).
- Reviewed: 2026-12-12, focused Sections 1.2–3.3 and 4.1–4.2; unreproduced.

## Mechanism and comparison boundary

Selects intermediate components for more accurate recomputation using a
consumer-Jacobian objective. Special nonlinearities admit inexpensive selection.
The baseline intermediate is computed first; the Jacobian is frozen under an
explicit local-stability assumption. Quantization is outside the paper’s scope.

This is a close comparator for consequence-aware precision decisions, including
RMS normalization and softmax. Sparse scalar recomputation is not a measured
fixed-panel schedule; the paper excludes efficient hardware implementation and
runtime comparison. Neither its first-order analysis nor its GPT-2 evidence
establishes our finite-arithmetic, activation-quantization or energy contract.

## Current-version refresh — 2026-12-12

[Primary v3](https://arxiv.org/html/2601.21623v3), focused Sections 3.2–3.3,
4.4 and Appendix B. RMS analysis remains relevant; softmax now uses a
probability-mass objective with componentwise counterexamples and a relaxed
normalization-independent threshold. Do not treat v1’s softmax selector as the
current baseline. Neither version supplies our finite network certificate.
