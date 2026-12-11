# On the Robustness of Sparse Randomized Sketching to FP16 Rounding on GPUs

- Citation key: `jeendgar2026sparsesketchrounding`.
- Authors: Jeendgar, Aryaman; Flint, Clément; Anzt, Hartwig.
- Version: arXiv2606.20195v2,2026.
- Source: [primary text](https://arxiv.org/html/2606.20195v2).
- Reviewed:2026-12-01; refreshed2026-12-12. Focused primary reading,
  SectionsII-A,III-D,IV-A–IV-C; no reproduction.

Studies sparse randomized projections with FP32 products and FP16
contribution conversion and accumulation. SectionIV-A separates product,
conversion and accumulation errors by adding intermediate exact sums;
this identity and its triangle bound require no independence. SectionIV-B
instead requires independent signs after conditioning on sign-removed
products and routing. Its conversion cross-term cancellation does not
control correlated errors of the running rounded accumulator,SectionIV-C.
Finite random-bit stochastic conversion is distinguished from ideal
unbiased stochastic rounding. CountSketch collisions/coherence impose
additional geometric limits.

For numerical precision observers, this is prior art for lower-precision
sketches and explicit error budgets. It does not directly certify a dense
two-operand INT8 residual projection or the downstream accept/recompute
decision. A proposed transfer must bound operand conversion AND accumulation,
preserve the stated random-law assumptions, and pay complete preparation
and observation costs. The reported GPU scatter/atomic results are not
energy or timing measurements for a systolic accelerator.
