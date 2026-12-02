# Assessing the Potential for Catastrophic Failure in Dynamic Post-Training Quantization

- Citation key: `frank2025catastrophicdptq`.
- Authors: Logan Frank; Paul Ardis.
- Publication: arXiv:2510.02457v1, 2025; preprint.
- Primary source: [versioned full text](https://arxiv.org/html/2510.02457v1).
- Reviewed: 2026-12-02. Focused reading: Section 3.2 introduction and Section 3.4; no reproduction.

## Mechanism and comparison boundary

Constructs robust/brittle network–policy pairs using distillation, reinforcement learning and quantization-aware training. The trained policy predicts per-example activation widths. Knapsack postprocessing constrains their summed width budget.

Network/policy interaction under a fixed nominal budget is established. Summed widths are not physical energy or execution time. The trained construction does not by itself establish sensitivity to another implementation's inverse rounding. Distinguish learned input-dependent policies from calibration-free hardware statistics and evaluate actual outputs alongside choices.
