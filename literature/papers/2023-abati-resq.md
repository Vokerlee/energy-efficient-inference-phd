# ResQ: Residual Quantization for Video Perception

- Citation key: `abati2023resq`.
- Authors: Abati, Davide; Ben Yahia, Haitam; Nagel, Markus; Habibian, Amirhossein.
- Publication: ICCV, 2023.
- Source: [paper](https://arxiv.org/abs/2308.09511v1); [full text reviewed](https://arxiv.org/pdf/2308.09511v1).
- Reviewed: 2026-11-14. Status: **full-text focused reading**.
- Reading focus: Section 4.2: per-pixel activation precision and Young-inequality error surrogate.
- Evidence: Analytical local error bound, calibrated quantizer policy, and video task evaluation.

## What it establishes

Quantizes temporal residuals and selects per-pixel activation precision from calibrated candidates using a norm-based output-error bound.

## Relevance to our goals

Direct prior art against claiming that deriving an online precision rule from local error is inherently new.

## Limits and transfer conditions

A local bound is not a global task-quality guarantee. Include stored reference features, reconstruction, policy evaluation, and mapping per-pixel modes to physical tiles.

## Current-policy comparison refresh — 2026-12-06

Re-read primary Sections4.1–4.2, equations9–11, and Appendix8 via the
[HTML full text](https://arxiv.org/html/2308.09511v1). Quantizer candidates are
calibrated separately; the live pixel/channel-shared policy uses quantization
residual norms and a weight norm, avoiding candidate receiving convolutions.
Its stopping rule compares the estimated benefit of adjacent precisions against
a fixed threshold, rather than certifying an absolute source-relative budget.

Appendix8 reports fixed-precision model runtimes on a prospective Snapdragon NPU
simulator. It must not be described as BOP-only evidence; these timings also do
not establish variable-window controller costs on another architecture.

For transfer, distinguish global convolution norm inequalities from pointwise
bounds requiring an explicit receptive-field domain. Producer-code alignment
certificates, initial quantization and final network quality are separate error
contracts. Generic online norm-based precision selection is already established.
