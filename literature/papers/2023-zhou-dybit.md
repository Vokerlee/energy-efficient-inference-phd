# DyBit: Dynamic Bit-Precision Numbers for Efficient Quantized Neural Network Inference

- Citation key: `zhou2023dybit`.
- Authors: Jiajun Zhou; Jiajun Wu; Yizhao Gao; Yuhao Ding; Chaofan Tao; Boyu Li; Fengbin Tu; Kwang-Ting Cheng; Hayden Kwok-Hay So; Ngai Wong.
- Version reviewed: arXiv:2302.12510v1, 2023-02-24.
- Related journal DOI: 10.1109/TCAD.2023.3342730; journal version not separately checked.
- Source: [primary full text](https://arxiv.org/html/2302.12510v1).
- Reviewed: 2026-12-01; focused full-text reading, Sections III-A–III-C.

## Mechanism and comparison boundary

DyBit encodes a value with variable-length exponent and fraction fields.
Shared row/column decoders and column encoders surround a configurable
systolic array; intermediate products use floating-point arithmetic. Output
encoding occurs before external-memory writeback. Low-width processing
elements reuse multiplication resources, with instruction-controlled modes.

Separate the value-dependent numerical format from layer precision selection:
Section III-C searches layer bitwidths with simulated latency and quantization
error constraints, then uses QAT. Thus adaptive representation and runtime
mode support do not establish an untrained current-block precision policy.
Conversely, calling the entire design static would erase its actual encoding
and configurable hardware.

Use as prior art for codecs at array boundaries, resource sharing and
hardware-aware precision costs. Its tapered format is not a shared-exponent
INT8 operand contract, and it does not demonstrate the same integer Winograd
headroom certificate. Reported speedups are not transferred to another array.
