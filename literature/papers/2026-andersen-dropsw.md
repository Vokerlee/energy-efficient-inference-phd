# Strassen–Winograd Matrix Multiplies and Apple Silicon: Two Fast Things That Go Fast Together

- Citation key: `andersen2026dropsw`.
- Author: David G. Andersen.
- Version: arXiv2612.03052v1,2December2026; author preprint.
- Source: [primary text](https://arxiv.org/html/2612.03052v1).
- Reading: focused Sections2–3 and5.2,2026-12-08; unreproduced.

## Mechanism and limits

DropSW wraps large GEMMs with shallow Strassen–Winograd recursion, fused
weight dequantization and output additions. A traffic-aware crossover model
explains why fewer multiplications can lose on high compute/bandwidth ratios.
Outlier-row peeling limits low-precision contamination between paired rows;
row rescaling can instead worsen a different error direction. Cross-request
batch invariance is an explicit limitation.

This is block matrix multiplication, not Winograd convolution. Its Apple GPU
and dense-LLM-prefill results do not establish digital-array energy or diffusion
quality. Use it as a comparator for paid transformations, local-to-network
numerical validation and selective fast-path isolation, not as evidence that
the target accelerator benefits from Strassen.
