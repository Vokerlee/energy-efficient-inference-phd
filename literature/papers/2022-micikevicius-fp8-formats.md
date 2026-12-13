# FP8 Formats for Deep Learning

- Citation key: `micikevicius2022fp8`.
- Authors: Micikevicius, Paulius; others.
- Publication: arXiv preprint, 2022.
- Source: [paper](https://arxiv.org/abs/2209.05433v2); [full text reviewed](https://arxiv.org/pdf/2209.05433v2).
- Reviewed: 2026-11-08. Status: **full-text focused reading**.
- Reading focus: Scaling discussion, format choices, and inference versus training evidence.
- Evidence: Format proposal and numerical experiments.

## What it establishes

Defines E4M3/E5M2 formats and explains the role of scaling; detailed scaling-factor selection is outside its main scope.

## Relevance to our goals

Separates representation range from the algorithm that predicts or measures it.

## Limits and transfer conditions

Format support is not autonomous hardware adaptation. Most training evidence cannot establish inference quality or energy for a new controller.

## Finite values, scale and rounding contracts

Focused revisit of Sections 2–3, Table 1 and the opening of Section 4 in
[version 2](https://arxiv.org/pdf/2209.05433v2), 2026-12-14; code and experiments
not reproduced. Table 1 gives E4M3 maximum 448 and minimum subnormal `2^-9`,
versus E5M2 maximum 57344 and minimum subnormal `2^-16`. Their normal
significands have four and three bits, including the implicit leading bit.
Other FP8 variants require separate parameters.

The paper separates rounding choice from interchange encoding, leaves scaling
heuristics outside its main scope, and distinguishes software scaling from
exponent-bias changes. Evaluating FP8 representations with wider arithmetic
does not validate a particular native accumulation or conversion path. Local
representation-error analysis must therefore specify its scale, clipping,
rounding and subnormal behavior separately.
