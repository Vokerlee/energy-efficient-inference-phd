# TensorRT quantized types and quantization schemes

- Citation key `nvidia2026trtschemes`.
- NVIDIA. [Inference library reference](https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/quantized-types-schemes.html). Living documentation, consulted 25 December 2026.
- Scope. INT4 weight restriction and the MXFP8 dynamic block scheme. No execution or performance comparison.

## Use

The documented INT4 scheme operates on weights in blocks of 64
or 128. It does not specify an INT4 activation path. The MXFP8
scheme instead derives scales dynamically for groups of 32, with
E4M3 data and E8M0 scales. A runtime restriction on INT4 is no
reason to rule out INT4 activations in [specialized kernels](2026-diffusers-activation-contracts.md).
Precision claims require both the runtime and the arithmetic format.
A dynamic choice of a scale also leaves open whether the activation
width was fixed before execution.
