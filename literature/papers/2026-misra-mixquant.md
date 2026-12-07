# MixQuant: Adaptive Mixed-Precision Quantization for Large Language Models

- Citation key: `misra2026mixquant`.
- Authors: Ashitabh Misra; Madhav Agrawal; Arham Jain; Tarek Abdelzaher.
- Source: [arXiv2607.23047v2](https://arxiv.org/html/2607.23047v2), revised2026-12-01.
- Reviewed2026-12-07: focused Sections3–4 and evaluation setup; preprint,
  code/results unreproduced.

## Mechanism and relevance

Offline calibration measures each layer/bitwidth distortion under random
quantized upstream configurations. Averaging produces budget-independent
scores. Solver-generated anchor plans calibrate AWQ/GPTQ parameters; a
regularized greedy allocator serves different deployment memory budgets.

This is a relevant comparator for sensitivity measurement and error propagation.
Scoring only unmodified upstream activations can misrepresent the inputs a
quantized policy actually receives. The setup uses3–8-bit linear weights,
8-bit activations and FP16 quantize/dequantize simulation. Reported memory is
packed linear-weight size without scale overhead; it is not accelerator energy.

## Comparison boundary

Deployment-budget adaptation follows prepared tables and parameters. It does
not establish calibration-free live activation-range/precision control in
hardware. Transfer its context-aware evaluation insight without treating its
offline scoring products as affordable runtime observers.

Our reading distinction: marginalization removes the table's explicit context
argument; it does not prove that the deployed network's true loss is additive
or free of cross-layer interactions. The paper's irreversibility motivation
also does not establish monotonic error growth: later transformations can
suppress or cancel particular output deviations. Preserve that boundary when
connecting sensitivity measurements to numerical propagation analysis.
