# Closing the Null Space: Guidance-Aware Quantization for Classifier-Free Diffusion

- Citation key: `shafi2026gamp`.
- Authors: Abdullah Al Shafi; Sumaiya Rahim Suma.
- Version: arXiv2607.08241v1,9July2026; preprint.
- Source: [primary text](https://arxiv.org/html/2607.08241v1).
- Reviewed: 2026-12-06. Status: **focused primary reading**, §§III–IV; implementation and benchmarks not reproduced.

## Mechanism and comparison boundary

GAMP calibrates guided predictions, profiles layer sensitivity offline and
assigns A4/A8 through a BOP-based greedy allocation. Its gap-only null-space
example shows why preserving a branch difference need not preserve the guided
output. This is relevant prior art for guidance-sensitive mixed precision,
not a current-block hardware selector.

The quality experiment uses a6.1M CIFAR-10 ADM student. The intermediate-rate
comparison interpolates measured uniform endpoints; it does not measure a
uniform A6 control. The reported INT8 slowdown diagnoses a software fallback,
not intrinsic arithmetic cost or accelerator energy.

The common-drift argument concerns a gap-only objective; it should not be
transferred unchanged to separately penalized branch outputs. Guided-output
agreement also does not by itself identify both branch errors. Sampler error
accumulation needs its actual update coefficients and propagation assumptions.
