# Quantization Error as a Metric for Dynamic Precision Scaling in Neural Net Training

- Citation key: `taras2018quantizationdps`.
- Authors: Ian Taras; Dylan Malone Stuart.
- Publication/version: ICLR2018 workshop-track manuscript; arXiv1801.08621v2, 2019-01-24.
- Source: [versioned primary PDF](https://arxiv.org/pdf/1801.08621v2).
- Reviewed: 2026-12-02. **Full-text focused reading**, Sections2–4 and Algorithm1.

## Mechanism and relevance

Uses stochastic fixed-point rounding and changes integer/fractional widths during training. Overflow and average per-value quantization-error statistics drive separate width adjustments. The experiment emulates quantization with custom Caffe layers on LeNet-5/MNIST and updates widths each training iteration.

Thus stochastic rounding plus live numerical-error feedback and dynamic precision is established prior work. Training is the control loop here; it does not establish an inexpensive inference-time bound on a receiving matrix product or on a diffusion trajectory.

## Transfer boundary

Its percentage statistic concerns source-value rounding, not the output error after multiplication by weights. The printed statistic's denominator and zero/sign handling require care before reuse. No physical target-array energy result, finite-RNG independence guarantee, or modern generative-model evaluation is inferred from this emulation. No results were reproduced.
