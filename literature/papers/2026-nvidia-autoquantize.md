# AutoQuantize: A Fast Automatic Mixed-Precision Assignment

- Citation key: `nvidia2026autoquantize`.
- Author: NVIDIA Model Optimizer Team.
- Version: dated 24 August 2026; documentation accessed 6 December 2026.
- Source: [official technical documentation](https://nvidia.github.io/Model-Optimizer/announcements/20260824-autoquantize.html).
- Status: **official-documentation reading**; sensitivity, cost, grouped decisions and limitations sections.

## Mechanism and comparison boundary

Scores candidate operator formats using squared output gradients times squared
quantization output errors. A scoring batch needs backward propagation and
local candidate replay. An ILP selects formats under an effective-weight-bit
budget; deployment-coupled operators can share a decision. A calibration loader
is required. This is automatic prepared assignment, not a cheap current-row
hardware selector.

The diagonal-Fisher approximation omits cross-coordinate interactions, and
individually scored operators do not capture all joint quantization effects.
The documentation explicitly identifies combinatorial effects and hardware
costs as further work. Generic automated mixed precision or recognizing such
interactions is therefore insufficient novelty.

Useful as a strong baseline for article-related precision-search methodology.
Its effective bits are a cost proxy over eligible weights, not measured SRAM
traffic, systolic-array energy or a source-activation budget. Do not equate
scoring time with deployment performance, or import its approximation as a
universal error guarantee.
