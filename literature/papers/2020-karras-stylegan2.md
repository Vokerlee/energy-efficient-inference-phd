# Analyzing and Improving the Image Quality of StyleGAN

- Citation key: `karras2020stylegan2`.
- Authors: Tero Karras; Samuli Laine; Miika Aittala; Janne Hellsten; Jaakko Lehtinen; Timo Aila.
- Publication: CVPR2020; arXiv1912.04958v2,23March2020.
- Sources: [primary full text](https://arxiv.org/html/1912.04958v2), [version record](https://arxiv.org/abs/1912.04958v2), [official implementation](https://github.com/NVlabs/stylegan2-ada-pytorch/blob/main/training/networks.py).
- Reviewed:2026-12-04. Status: **full-text focused reading**, Section2.2 Equations1–3 and AppendixB weight demodulation/performance optimizations; official `modulated_conv2d` fused/unfused paths inspected, not executed.

## Existing mechanism

Input-dependent channel modulation can be applied to activations or convolution
weights. Equation1 moves the gain to weights; Equations2–3 add weight-based
demodulation. AppendixB handles per-sample weights using grouped convolution.
The official implementation exposes both activation-scaled and weight-modulated
execution. Thus moving a live uniform channel gain across a linear operator is
established, including an implemented generative-model example.

## Limits for adaptive integer inference

Weight-based demodulation assumes input statistics; it does not reproduce an
arbitrary input-dependent normalization. Integer execution additionally needs
current weight ranges, recoding, scale storage and programming. Fused versus
unfused floating arithmetic is not necessarily bit-identical. Reduced activation
scaling work alone does not establish lower traffic or energy; fixed-weight
reuse and batch contexts may favor activation-side processing. This source does
not establish that an adaptive integer operand-placement policy is new or useful.
