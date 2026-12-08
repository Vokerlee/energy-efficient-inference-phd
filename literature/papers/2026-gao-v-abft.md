# V-ABFT: Variance-Based Adaptive Threshold for Fault-Tolerant Matrix Multiplication in Mixed-Precision Deep Learning

- Citation key: `gao2026vabft`.
- Authors: Yiheng Gao and Qin Hua and Zizhong Chen.
- Publication/version: arXiv2602.08043v1,8February2026; preprint.
- Source: [primary text](https://arxiv.org/html/2602.08043v1).
- Reviewed: 2026-12-09. Focused primary reading: Sections2.2,3.1–3.6; proofs and assumptions scrutinized, experiments not reproduced.

## Mechanism and comparison boundary

V-ABFT verifies matrix products using checksums and a data-dependent
threshold estimated from extrema and means. Single-error localization assumes
at most one significant corrupted position per row. Statistical coverage uses
noise assumptions; deployment also calibrates a hardware-dependent error factor.
Reported zero false positives are experimental, not universal certification.

The variance inequality in Theorem1 is valid after averaging, but its written
pointwise proof step is false: for values0,0,0,4, mean1 gives variance3 while
the last squared deviation is9. Averaging the convex secant bound proves the
stated variance result. FP32 accumulation also does not generally imply only
one final rounding; establish the actual primitive separately.

Checksums may miss coherent multi-element errors. They are relevant low-cost
observers, not automatic dense quantization-error or task-quality certificates.
No target-array cost or result was reproduced.
