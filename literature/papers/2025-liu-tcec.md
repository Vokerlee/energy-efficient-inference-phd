# Error Propagation Mechanisms and Compensation Strategies for Quantized Diffusion Models

- Citation key: `liu2025tcec`.
- Authors: Songwei Liu; Hong Liu; Fangmin Chen; Xurui Peng; Chenqian Yan; Lean Fu; Xing Mei.
- Publication: arXiv:2508.12094v1, 2025-08-16.
- Source: [paper](https://arxiv.org/abs/2508.12094v1); [reviewed full text](https://arxiv.org/html/2508.12094v1).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§3.1–3.3, §4.1 and Appendix 7.1; solver-extension formulas screened, not reproduced.

## Contribution and relevance

TCEC derives an approximate recurrence for quantization error across diffusion
steps. Channel/timestep correction coefficients are fitted offline from cached
full-precision and quantized predictions. At inference, corrections use current
and previous quantized predictions. Runtime correction is therefore distinct
from learning its coefficients online.

Its simplified recurrence neglects the noise-predictor input Jacobian and
truncates temporal history. The evaluated quantization builds on SVDQuant,
including rank 16/32 auxiliary branches; nonlinear/normalization operations
remain unquantized. These are not free scalar-only quantization baselines.

## Comparison boundary

Error-propagation-based compensation in diffusion is prior art. The reported
low correction overhead on a GPU does not establish target-array cost or the
cost of its complete quantization backend. §6 identifies within-denoiser
inter-layer accumulation as outside its theory.

Our inference from Appendix 7.1: comparing norm upper bounds does not guarantee
that every corrected trajectory has smaller actual error; signed contributions
may cancel. Treat the contraction and temporal-truncation conditions as
assumptions, not universal properties of trained networks. The method and its
quality claims were not reproduced here.
