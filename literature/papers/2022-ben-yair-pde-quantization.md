# Quantized Convolutional Neural Networks Through the Lens of Partial Differential Equations

- Citation key: `benyair2022pdequant`.
- Authors: Ido Ben-Yair; Gil Ben Shalom; Moshe Eliasof; Eran Treister.
- Version: arXiv:2109.00095v2, revised 3 August 2022; first submitted 2021.
- Sources: [record](https://arxiv.org/abs/2109.00095); [primary text](https://arxiv.org/html/2109.00095v2).
- Reviewed: 2026-12-11. Focused Sections 4.1, 5 and 5.2; experiments, implementation and complete proof audit not reproduced.

## Mechanism and comparison boundary

TV smoothing and symmetric residual architectures reduce quantization
sensitivity. The paper separates newly injected errors from propagation of
the previous error. Its stability argument uses a monotone Lipschitz
activation, bounded local errors and a step-size condition. The MobileNet
variant changes operators and removes an intervening nonlinearity.

Spatial coherence, smoothing for quantization and stability-based error
analysis are established prior. This is different from observing current
errors while preserving a frozen graph. SiLU is not globally monotone;
its Lipschitz constant alone cannot justify the nonnegative secant assumption.
Also, strict contraction needs more than an upper spectral bound when null
directions remain. No current-tile precision policy or target-chip saving
was verified in this reading.
