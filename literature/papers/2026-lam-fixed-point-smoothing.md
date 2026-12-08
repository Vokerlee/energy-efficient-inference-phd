# Fixed-Point Smoothing for Group-Wise Quantization

- Citation key: `lam2026fixedpointsmoothing`.
- Authors: Ba-Thinh Lam; Tam Ngoc-Bang Nguyen; Jingyi Xu; Srijan Das; Hieu Le.
- Version: arXiv2612.05140v1,3December2026; author preprint.
- Source: [primary text](https://arxiv.org/html/2612.05140v1).
- Reading: focused Sections3.2–3.4, implementation and AppendixF,2026-12-08; unreproduced.

## Mechanism and boundary

Calibration activations jointly refine channel smoothing under shared group
maxima. Damped fixed-point updates target an output-error model; held-out
calibration prompts select the iterate. Existing inference kernels are retained.

Training-free does not mean calibration-free. Here fixed point describes an
iteration, not integer arithmetic. This is prior work for group interactions,
not a demonstrated cheap current-tile hardware controller or an end-to-end
accuracy certificate.
