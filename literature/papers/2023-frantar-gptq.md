# GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers

- Citation key: `frantar2023gptq`.
- Elias Frantar; Saleh Ashkboos; Torsten Hoefler; Dan Alistarh.
- ICLR 2023; arXiv:2210.17323v2, 22 March 2023.
- [Primary text](https://arxiv.org/html/2210.17323v2).
- Focused reading, 15 December 2026: Section 4, including lazy batch updates,
  Cholesky reformulation and Algorithm 1. Kernels, appendices and experimental
  results were not independently audited or reproduced.

## Existing method and transfer boundary

GPTQ uses a calibration-input reconstruction objective for prepared weight
quantization. A shared coordinate order permits shared inverse-Hessian work.
Deferred updates improve memory utilization without reducing the theoretical
arithmetic count. Damping and a Cholesky formulation stabilize the inverse
information used for error compensation.

These are established controls for proposed feedback simplifications. Their
metric, setup and cost differ from live activation quantization against a
receiving weight matrix. The reported damping fraction is specific to the
paper's Hessian convention; importing it does not establish a suitable
activation objective. Exact-arithmetic rewrites require separate finite-word
analysis. GPU timing is not target accelerator latency or energy.
