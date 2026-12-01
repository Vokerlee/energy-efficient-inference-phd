# VS-Quant: Per-vector Scaled Quantization for Accurate Low-Precision Neural Network Inference

- Citation key: `dai2021vsquant`.
- Authors: Dai, Steve; Venkatesan, Rangharajan; Ren, Haoxing; Zimmer, Brian; Dally, William J.; Khailany, Brucek.
- Publication: MLSys, 2021.
- Source: [paper](https://arxiv.org/abs/2102.04503v1); [full text reviewed](https://arxiv.org/pdf/2102.04503v1).
- Reviewed: 2026-11-30. Status: **full-text focused reading**.
- Reading focus: §§4.1–4.4 and 5; refreshed live maximum, scale representation and vector-MAC boundaries.
- Evidence: Inference-quality experiments and hardware cost evaluation.

## What it establishes

Uses small vectors with separate scales and a two-level scale representation to improve low-precision inference.

The PTQ experiment in Table 3 uses static maximum calibration for weights and
dynamic maximum calibration for activations. Runtime activation scaling is
therefore explicit prior art. §4.3 also warns that short vectors may provide
too few samples for statistically useful percentile or entropy calibration.

Two-level scaling combines a low-bit integer vector scale with a coarse
floating-point scale. A vector dot product is multiplied by its two operand
scales after reduction. Metadata overhead is M/(VN) for M scale bits, V values
and N bits per value; this counts stored bits, not transaction padding.

## Relevance to our goals

A baseline for scale granularity and hardware support while keeping activation adaptation central.

## Limits and transfer conditions

Group-wise scaling already exists. Distinguish calibration, runtime scale generation, and variable precision; this paper does not establish that our proposed autonomous policy is new.

A physical reduction spanning several independently scaled vectors needs
scaled partial sums or prior scale reconciliation. The result cannot be
transferred to a single-scale wider dot product without that cost.

## Scale-format refresh, 2026-12-01

Re-read equations7a–7d, Tables5–7 and the PPU description in Section5.
The single-level scale is maximum magnitude divided by the integer limit;
it is not restricted to powers of two. FP16/FP32 scale controls are explicit,
and the PPU uses maximum reduction, reciprocal and shifting. Consequently,
POT-only errors in our prototypes do not establish that the same integer
width is intrinsically inadequate. Charge richer scale metadata and logic,
then compare it as established prior art rather than a new quantization idea.
