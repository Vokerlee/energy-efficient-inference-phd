# Efficient Quantization Training with Stochastic Rounding via Structured Subspace Randomness

- Citation key: `wang2026s3r`.
- Authors: Zeyu Wang; Yiheng Duan; Tao Chen; Donghyun Koo; Sihan Liu; Wenbo Zhang; Chuan He; Liang Liu.
- Version: arXiv:2610.36587v1, 2026-10-27; preprint.
- Source: [primary manuscript](https://arxiv.org/html/2610.36587v1).
- Reviewed: 2026-12-02. Focused full-text reading: SectionsII(B–C),III andIV(D).

## Mechanism and relevance

S3R quantizes an upstream gradient once for both backward products and broadcasts one stochastic threshold per token. S3R-EC corrects structured realized mean error. TPUv5p training benchmarks explicitly account for vector-unit RNG overhead. Shared thresholds, reused operands and inexpensive structured correction are existing work.

## Transfer boundary

Marginal unbiasedness does not imply independent lane errors. The paper derives shared-threshold covariance and distinguishes average covariance reduction from individual-output guarantees; unequal residuals can make some corrected outputs noisier. Seven-bit threshold discretization also requires a bias allowance. Training convergence and software throughput do not establish pretrained diffusion-inference quality or target-device energy. Independent-noise confidence bounds cannot be reused unchanged after broadcasting. No training, throughput or correction result was reproduced here.
