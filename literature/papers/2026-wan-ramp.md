# RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models

- Citation key: `wan2026ramp`.
- Authors: Ke Wan; Chen Chen.
- Version: arXiv2610.13041v1, 9 October 2026; preprint.
- Source: [primary text](https://arxiv.org/html/2610.13041v1).
- Reading: focused Sections 3–4, 6.1 and Appendix A.1–A.2, 2026-12-12; unreproduced.

## Mechanism and comparison boundary

RAMP schedules early FP8 linear operations and terminal BF16 refinement in
recurrent-depth prefill. The default Huginn experiment uses 24/8 steps;
hidden states and other operations retain BF16.

The theorem minimizes an upper bound at a fixed number of quantized steps,
assuming local contraction and one uniform perturbation allowance. It does
not optimize realized errors with unequal injection magnitudes, or establish
contraction from a few sampled perturbations. Reference-precision continuation
starts from the changed state rather than restoring the reference trajectory.

This is a relevant compute-intensive comparator. Its depth schedule differs
from a current-block, observation-driven precision decision. Generalizing
error attenuation into precision placement is already prior; diffusion,
hardware cost and noncontractive branches need their own analysis.
