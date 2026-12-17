# Frame Quantization of Neural Networks

- Citation key: `czaja2025framequantization`.
- Authors: Wojciech Czaja and Sanghoon Na.
- Publication: Journal of Fourier Analysis and Applications 31, 49, 2025.
- Source: [open-access article](https://doi.org/10.1007/s00041-025-10182-7).
- Reviewed: 2026-12-17, abstract, Algorithm 1, §5.1 and §6.4.

The method represents pretrained weight rows or columns by an expansion in
a prepared unit-norm tight frame and quantizes the expansion coefficients
using first-order sigma-delta. Frame redundancy and coefficient resolution
jointly determine storage and approximation error. The numerical section
includes a ResNet-18 weight-quantization comparison.

This is a neural-network precedent for frame-based feedback and
order-sensitive reconstruction bounds. Its stored frame representation
introduces a different contraction and storage requirement from live
rounding of activations into an existing matrix instruction's codebook.
The reviewed sections cover post-training weight and bias quantization.
The focused reading did not reproduce the experiments.
