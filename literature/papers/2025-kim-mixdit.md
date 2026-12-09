# MixDiT: Accelerating Image Diffusion Transformer Inference with Mixed-Precision MX Quantization

- Citation key: `kim2025mixdit`.
- Authors: Daeun Kim; Jinwoo Hwang; Changhun Oh; Jongse Park.
- Version: author manuscript, IEEE Computer Architecture Letters 24(1), 2025.
- Source: [primary PDF](https://jinuhwang.github.io/papers/2025-cal-mixdit.pdf).
- Reviewed: 2026-12-09. **Focused primary reading**, §§III–V, including hardware configuration and simulator methodology. Implementation not reproduced.

## Mechanism and limits

Prepared channel/head magnitude rankings assign MX6 or MX9. The precision
fractions are selected offline by generated-image quality and modeled latency.
The hardware reorders channels using per-layer/timestep tables, converts MX
formats and executes them on precision-flexible systolic processing elements.

Thus activation scaling/conversion during inference coexists with prepared
precision allocation. This is a close hardware comparator, not evidence that
autonomous current-block selection is already supplied by this mechanism.

Evaluation combines numerical models with a DaCapo-based accelerator simulator
and GPU baselines. Conversion latency is described as hidden by the pipeline;
this is not a measured zero-energy conversion. Compare actual precision modes,
operand/result traffic and scheduling before transferring its speedups to
another array. No hardware-energy result is reproduced here.
