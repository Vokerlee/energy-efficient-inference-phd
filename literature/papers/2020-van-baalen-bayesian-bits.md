# Bayesian Bits: Unifying Quantization and Pruning

- Citation key: `vanbaalen2020bayesianbits`.
- Authors: Mart van Baalen; Christos Louizos; Markus Nagel; Rana Ali Amjad; Ying Wang; Tijmen Blankevoort; Max Welling.
- Source: [2020 primary text](https://arxiv.org/html/2005.07093v3).
- Reading: primary §2, particularly §§2.1–2.2, on2026-12-07; unreproduced.

## Mechanism and comparison boundary

The quantizer decomposes increasing precision into a coarse value plus recursively quantized residuals. Learned stochastic gates control successive2/4/8/16-bit stages; disabling the first gate also enables pruning. Gates, scales and network parameters are optimized from data.

Residual precision and its combination with pruning are established ideas. Here power-of-two bit widths do not mean power-of-two quantization steps: the stated refinement grids have their own ratios. This is not the same arithmetic contract as nested8/9-bit binary grids. A new live policy must demonstrate its own inexpensive source decisions, metadata, receiving corrections and quality; invoking residual quantization alone does not establish a contribution.
