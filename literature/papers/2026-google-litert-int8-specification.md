# LiteRT 8-bit quantization specification

- Citation key: `google2026litertint8`.
- Source: Google AI Edge, [official specification](https://developers.google.com/edge/litert/conversion/tensorflow/quantization/quantization_spec).
- Year denotes access:2026-12-13.
- Reviewed: summary, signedness, per-axis and symmetric/asymmetric sections. Reference kernels and operator conformance not reproduced.

## Relevant contract

The specification distinguishes symmetric weight codes[-127,127], zero-point0,
from activation codes[-128,127] with an admitted zero-point. Thus a symmetric
magnitude bound127 does not describe every signed INT8 activation codebook.

## Comparison boundary

The inspected specification does not prescribe live power-of-two scale selection
or a common adverse source for overlapping quantizer tests. Codebook, offset,
scale rule and source format require separate contracts before applying such
an analysis. This is a specification comparator, not experimental evidence.
