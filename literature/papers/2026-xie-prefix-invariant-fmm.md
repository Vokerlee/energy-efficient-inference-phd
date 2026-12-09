# Beyond Accuracy: Prefix-Invariant Realizations of Low-Precision Fast Matrix Multiplication

- Citation key: `xie2026prefixfmm`.
- Authors: Shuxiao Xie; Shuyang Xie; Yuan Cao; Dezhi Ran; Wei Yang; Tao Xie.
- Source: [primary text, v2](https://arxiv.org/html/2609.39816v2), arXiv2609.39816v2,24November2026.
- Reviewed:2026-12-08. Focused primary reading of Sections2.2–2.3/4.2–4.4/5; not reproduced.

## Mechanism and comparison boundary

Defines a quantized reference including codes, K-group scales, rescaling order and output format. Bounded-code Strassen reproduces that operator bitwise when mixed operands fit INT8, every accumulator is exact, and each call stays within one scale group. Exact cancellation preserves row locality despite intermediate row mixing. Full-range overflow correction adds products; bounded-code certification trades effective resolution. Section5 separates multiplication savings from optimized GPU/serving performance.

This directly overlaps generic integer-exact fast lowering and cost-only realization selection. Current-input range admission, a particular convolution inverse and finite hardware storage/ports remain separate questions; absence is not established by this reading. Fixed K256 hardware also needs issued-vector accounting: splitting a scale group into shorter products can waste lanes despite lower algebraic rank. GPU timings are not target-array cycles or energy.

## Focused revisit: static certificate and live overflow work, 2026-12-09

Primary Section4.2 Proposition1 and its following paragraph state sufficient
coefficient/code-bound conditions checked before inputs are seen. They certify
the declared code domain, not a measured per-source eligibility rate. Section4.3
and AppendixD separately split actual overflowing sums into INT8 remainders and
residuals. That correction depends on current values; the whole method cannot
be called offline-only.

The inspected construction splits the inner scale group across smaller block
products. A fixed native-K array must price their padding, while an overlapping
convolution has additional structure. These sections do not instantiate our
specific convolution rank menu or operand-feeder schedule; this is a precise
comparison, not proof of their absence throughout the paper or of new priority.
Generic exact cancellation/cost-only selection remains established prior art.
