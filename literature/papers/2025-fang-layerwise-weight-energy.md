# Layer-wise Weight Selection for Power-Efficient Neural Network Acceleration

- Citation key: `fang2025weightenergy`.
- Authors: Jiaxun Fang; Grace Li Zhang; Shaoyi Huang.
- Version: arXiv 2511.17123v3, 16 December 2025; preprint.
- Sources: [record](https://arxiv.org/abs/2511.17123v3); [primary full text](https://arxiv.org/html/2511.17123v3).
- Reviewed: 2026-12-08. **Full-text focused reading**, Sections 3–5. Results and theoretical claims not independently reproduced.

## Mechanism and useful methodology

Profiles activation and grouped partial-sum transitions separately per layer.
Combines those statistics with fixed-weight MAC characterization, then maps
convolution tiles onto a 64×64 weight-stationary array. Prepared weight-set
restriction and pruning are optimized within quantization-aware training.

## Evidence boundary

Sections 3 and 5 describe Modelsim switching simulation and Synopsys/NanGate
15 nm estimates. These are convolution-layer estimates, not measured silicon
or a universal energy breakdown. The tile model explicitly assumes no
inter-tile reuse. Fixed-weight power changes do not establish that activation
payload or MAC counts alone predict energy.

This supports separating internal multiplier/accumulator activity from operand
transport and memory actions. Preparing the weight set differs from a live,
calibration-free activation controller. The preprint retains template metadata
and a Figure 1 placeholder; quantitative transfer needs independent validation.
