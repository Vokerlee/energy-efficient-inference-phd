# Chiplet aware adaptable quantization

- Citation key: `sheikh2024chipletquantization`.
- Authors: Bilal Shafi Sheikh; Tameesh Suri; Nathaniel See; Sutapa Dutta; Yun-Ting Sun; Udaykumar Diliprao Hanmante; Naveed Zaman.
- Source: [primary text](https://patents.google.com/patent/WO2024253762A1/en).
- Reviewed:2026-12-01. Patent publication WO2024253762A1,2024-12-12, original assignee Applied Materials Inc. Focused technical reading of the Fig.5 running-statistic pipeline; no implementation reproduced or legal assessment.

## Mechanism and comparison boundary

Discloses hardware quantization before memory write, using previous-tensor
statistics while collecting current statistics for later tensors. Describes
EMA ranges, percentile clipping and mixed partial-result widths. Thus generic
producer-side predictive hardware quantization is established technical
prior art. Compare actual initialization, prediction failures, buffering,
observer cost and arithmetic contracts. The disclosure does not itself
validate our convolution feeder, downstream quality bound or target-chip
energy. Patent text is not a measured implementation or a legal conclusion.
