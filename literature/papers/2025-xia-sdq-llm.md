# SDQ-LLM: Sigma-Delta Quantization for 1-bit LLMs of any size

- Citation key: `xia2025sdqllm`.
- Authors: Junhao Xia; Ming Zhao; Limin Xiao; Xiujun Zhang.
- Version: arXiv2510.03275v1, dated27 September2025; preprint version reviewed.
- Source: [primary text](https://arxiv.org/html/2510.03275v1).
- Reviewed: 2026-12-09; Sections3.2–3.5/4.1. No reproduction or code verification.

## Mechanism and comparison boundary

Oversamples weights, applies sigma-delta quantization and uses Hadamard
transforms with blockwise GPTQ-style compensation. MultiOSR distributes
oversampling using weight statistics. Inference also upsamples activations
to match the expanded weight representation. Section4.1 specifies calibration;
this is not an autonomous calibration-free activation controller.

The receiving activation is described as a low-pass filter, but general
neural activations need not meet that condition. Quantization-error cancellation
must be evaluated after the actual receiving product.

The displayed SDQuant pseudocode overwrites its integrator without the
previous-integrator addition present in Equation7. This textual discrepancy
requires implementation checking; it is not evidence that the executed code
has that behavior.

Oversampling and low-bit storage do not establish fixed-array speed or energy
savings. Price expanded operand delivery, transforms, resampling, scales and
accumulation before transferring the reported model-quality results to hardware.
