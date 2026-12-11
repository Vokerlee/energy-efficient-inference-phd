# Analysis of Floating-Point Matrix Multiplication Computed via Integer Arithmetic

- Citation key: `abdelfattah2026integergemmanalysis`.
- Authors: Ahmad Abdelfattah; Jack Dongarra; Massimiliano Fasi; Mantas Mikaitis; Françoise Tisseur.
- Version: [arXiv2506.11277v3](https://arxiv.org/abs/2506.11277v3), 8 May 2026; first submitted in 2025.
- Source: [primary PDF](https://arxiv.org/pdf/2506.11277v3).
- Reviewed: 2026-12-11. Full-text focused reading of Section 3, the opening of Section 4, Section 4.1 and Section 4.4 through its carry/level construction. Remaining proofs, experiments and implementation were not audited or reproduced.

## Mechanism

Floating operands are decomposed into integer slices. Bounded integer products
are computed exactly, converted and rescaled, then accumulated in floating
point. Slice count trades multiplication work for accuracy. Operand truncation
and final accumulation rounding are analyzed separately. Badly scaled rows
or columns can impair accuracy or efficiency.

Section 4.4 already groups partial products into exactly accumulated levels,
accounting for significand capacity, exponent alignment and carry positions.
Exact integer products do not make every cross-level merge exact.

## Relevance and limits

Accuracy-driven slice selection and representability-based exact grouping are
existing mechanisms. They belong among controls for adaptive arithmetic, not
new claims based solely on a neural workload.

Reproducing one device's ordered intermediate rounding is a different target
from approximating the real matrix product accurately. That difference alone
does not establish novelty. Any simulator shortcut needs its own arithmetic
equivalence domain. Charge slice conversion, extra products, scale alignment
and merges; do not identify GPU time with target-array energy. This reading
provides no measured benefit for our proposed hardware.
