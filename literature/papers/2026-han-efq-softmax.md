# EFQ-Softmax: Exp-Free Quantization for Softmax

- Citation key: `han2026efqsoftmax`.
- Authors: Haohui Han; Yuming Wan; Hongni Wang; Pengcheng Xie; Xiaodong Yan; Runqi You; Wencong Zhang.
- Version: arXiv2609.09721v1, 9 September2026; preprint.
- Source: [primary text](https://arxiv.org/html/2609.09721v1).
- Reviewed: 2026-12-09; focused primary reading of SectionsII–III, equations8–14 and Algorithms1–3. Experiments inspected for scope, not reproduced; implementation not audited.

## Mechanism and comparison boundary

Generates block-scaled nonnegative E2M1 probability codes directly from shifted
scores. A live block maximum sets an exponent-only scale. An affine rule with
floor and clipping produces the codes, avoiding dense elementwise exponentials
and a separate probability quantization pass. The historical row-rescaling
exponential remains. The same decoded operand updates numerator and denominator.

The affine threshold parameters are selected offline by attention-output error
on representative calibration blocks and remain fixed during inference. Live
scale selection therefore coexists with prepared code-generation parameters.
This is neither wholly offline nor an autonomous error-budget controller.

The inspected mechanism does not introduce value-side quantization, residual
feedback or per-execution error certificates. Its denominator consistency is
an essential existing control for proposed probability quantizers. Calibration
requires reference outputs; a purported exp-free runtime observer cannot
silently recompute the full exponential tile to measure its exact error.

Language, vision-language and video-generation quality are evaluated separately
from A5 vector-stage timing. Neither metric establishes target-systolic-array
energy or complete attention speedup. FP4 execution is not assumed native to
the target BF16/FP8 array.
