# CoS-VQ: Coordinated Shared-Scale Vector Quantization for Large Language Models

- Citation key: `xu2026cosvq`.
- Authors: Zukang Xu; Zhixiong Zhao; Xing Hu; Zhe Jiang; Xin Si; Dawei Yang.
- Version: arXiv:2610.37336v1, 27 October 2026.
- Source: [primary text](https://arxiv.org/html/2610.37336v1).
- Reviewed: 2026-12-12, full-text focused reading: Sections 4.1–4.2, Equations 4–11; unreproduced.

## Mechanism and comparison boundary

Optimizes shared scales and discrete weight-code choices with a residual-aware
quadratic majorizer. Off-block interactions are bounded by block spectral
norms. Candidate lower envelopes permit coordinated updates; stored results
receive a true-error acceptance check.

This is concrete prior for separable quadratic bounds and joint scale/code
optimization. It prepares weights using calibration outputs, rather than
monitoring a realized activation error during live inference. Generic
majorization is therefore not a new contribution. A sparse-correlation
observer would need its own observation, arithmetic, cost and usefulness
analysis. Code, proof artifacts, model quality and hardware costs were not
reproduced; the inspected sections do not settle every possible runtime
implementation.
