# You Had One Job: Per-Task Quantization Using LLMs' Hidden Representations

- Citation key: `levi2026taq`.
- Authors in reviewed v4: Amit LeVi; Raz Lapid; Rom Himelstein; Chaim Baskin; Ravid Shwartz-Ziv; Avi Mendelson.
- Version: arXiv:2511.06516v4, 2026; versioned manuscript. Earlier indexed author lists differ; this entry follows the reviewed text.
- Source: [primary text](https://arxiv.org/html/2511.06516v4).
- Reviewed: 2026-12-12, focused Sections 4.1–4.4. Implementation and benchmark results not reproduced.

## Mechanism and comparison boundary

Allocates layer weight precisions from task calibration prompts under a bit
budget. Scores use hidden-representation information/stability, label-based
single-layer degradation, or output KL under additive uniform activation noise.
The KL noise scale approximates a four-bit step from calibration ranges.

Task-dependent sensitivity and precision allocation are therefore established
comparators. The label-based marginal ranking is explicitly not a joint optimum.
A noise-proxy score is not a conditional error certificate for a different
live quantizer, changing upstream state or a hardware accumulation mode.
Those distinctions need separate evidence rather than a generic novelty claim.
