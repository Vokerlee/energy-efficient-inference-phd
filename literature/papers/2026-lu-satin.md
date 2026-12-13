# SATIN: a sparse attention application-specific instruction-set processor with custom mixed-precision extensions for energy-efficient edge inference of transformer large language models

- Citation key: `lu2026satin`.
- Author: Zhaoyu Lu.
- Publication: Journal of King Saud University Computer and Information Sciences38,Article884;25September2026; DOI10.1007/s44443-026-01313-1.
- Source: [publisher full text](https://link.springer.com/article/10.1007/s44443-026-01313-1).
- Reviewed: 2026-12-13. Focused Sections3.1–3.5,4.7,5.2 and5.4–5.5, including Equations4,7–15. Hardware, code and benchmarks not reproduced.

## Mechanism

MSB-first partial scores drive token retention, value precision and bit-plane fetching through a custom RISC-V interface. Pruning is represented by zero precision. These are genuinely runtime controls; model-specific sensitivity calibration remains in the compiler. Section5.2 reports512 calibration samples when weights change.

## Certificate and comparison scope

The local score residual, relative-threshold decision, value truncation, renormalized pruning and end-to-end task degradation are distinct guarantees. Their range, threshold and arithmetic assumptions need separate checks. Section5.5 explicitly calls Equation13 a first-order estimate; calibration and no violations on evaluated tasks do not by themselves prove an all-input task-accuracy guarantee.

The reported evaluation uses synthesis and fixed-point simulation, not fabricated silicon. Gather/scatter, compaction, partial-word access and control-loop latency remain explicit limitations. This is strong prior against generic novelty claims for combining runtime precision, sparsity, memory fetching and ISA under one budget. [Coffee](2026-chen-coffee-elastic-precision.md) is another calibrated hardware control comparator.
