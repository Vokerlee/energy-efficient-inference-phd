# NKI quantize_mx and nc_matmul_mx on NeuronCore

- Citation key `aws2026neuronmxpair`.
- AWS Neuron SDK 2.31.1. [Vector conversion](https://awsdocs-neuron.readthedocs-hosted.com/en/v2.31.1/nki/api/generated/nki.isa.quantize_mx.html) and [tensor multiplication](https://awsdocs-neuron.readthedocs-hosted.com/en/v2.31.1/nki/api/generated/nki.isa.nc_matmul_mx.html). Consulted 25 December 2026.
- Scope. Instruction semantics, supported inputs, grouping and execution engines. No hardware run or latency inference.

## What hardware decides

The program issues quantize_mx on NeuronCore-v4 or later. The Vector
Engine derives a scale from each current group of 32 half-precision
or BF16 inputs, rescales and converts to MXFP8. The grouping spans
eight partitions and four elements within each. The two destinations
carry FP8 values and their scales.

The Tensor Engine instruction consumes scaled operands and applies
their scales in multiplication. Its documentation includes MXFP4 as
well as MXFP8. This does not extend the output types of quantize_mx.
Nor does either instruction select a model accuracy target or decide
which consumer may accept an approximation.

## Use

Any proposed automatic choice of whether to narrow an activation
needs a stronger comparison than a scalar host conversion. Include
a program that explicitly requests a hardware reduction and conversion,
pays for the scale path and preserves the high-precision input if
another consumer still needs it.
