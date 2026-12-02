# Stochastic Rounding in Low-Precision Transformer Inference: A Variable-Precision Emulation Study of a Small GPT-2

- Citation key: `chatelain2026roundinginference`.
- Authors: Yohan Chatelain; Pablo de Oliveira Castro.
- Version: arXiv:2610.01889v1, 2026-10-01; preprint.
- Source: [primary manuscript](https://arxiv.org/abs/2610.01889v1).
- Reviewed: 2026-12-02. Focused full-text reading: Sections3–5 and6.4.

## Mechanism and relevance

PRISM emulates configurable significand precision and rounding at individual arithmetic operations. It analyzes projection reduction error and output-softmax drift/variance. Reported DistilGPT-2 results favor stochastic rounding at MLP projections but nearest rounding at the output head. Rounding placement itself is therefore prior art.

## Transfer boundary

The experiments round elementary operations at the selected precision while preserving binary32 exponent range. This differs from quantizing activations once and accumulating their products in FP32. The study uses one small model and text prefix; it does not establish a universal inference-rounding assignment or diffusion-quality guarantee. Its explicit reduction-order/hardware limitations support matched receiving-arithmetic controls. No benchmark or theorem was reproduced here.
