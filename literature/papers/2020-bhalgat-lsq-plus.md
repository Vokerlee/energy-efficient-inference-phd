# LSQ+: Improving Low-Bit Quantization through Learnable Offsets and Better Initialization

- Citation key: `bhalgat2020lsqplus`.
- Authors: Yash Bhalgat; Jinwon Lee; Markus Nagel; Tijmen Blankevoort; Nojun Kwak.
- Publication: arXiv2004.09576v1,2020; preprint reviewed.
- Source: [primary paper](https://arxiv.org/pdf/2004.09576).
- Reviewed: 2026-12-04. Status: **full-text focused reading**, §§3.1–3.2,4.1,5.1.

## Mechanism and comparison boundary

Quantization-aware training learns activation scale and offset; MSE-based
initialization reduces training instability. Skewed activations motivate an
offset: unsigned clipping loses negative values, while symmetric signed ranges
spend many codes on a small negative interval.

This is prior art for exploiting activation asymmetry, not a current-input
integer observer. A runtime variant must charge offset selection, metadata and
reconstruction rather than claim asymmetric quantization itself as new. The
paper's offset folding into a matrix bias assumes prepared parameters; it
cannot be copied unchanged to input-dependent offsets or across nonlinear
consumers. Its trained-model results do not establish calibration-free accuracy.
