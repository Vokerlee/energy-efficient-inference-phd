# CVMAX: Accelerator Architecture with Polar Form Multiplication for Complex-Valued Neural Networks

- Citation key: `lee2025cvmax`.
- Authors: Hyunwuk Lee; Sungbin Kim; Sungwoo Kim; Won Woo Ro.
- Source: [publisher abstract](https://ieeexplore.ieee.org/abstract/document/11133125), [author laboratory metadata](https://thecosmiclab.github.io/publications/); DAC2025,1–7, DOI10.1109/DAC63849.2025.11133125.
- Reviewed:2026-12-08. Publisher-indexed abstract and author bibliography; full arithmetic/circuit text not accessed. Not reproduced.

## Mechanism and comparison boundary

Combines a polar representation, shift quantization and dedicated hardware for complex-valued networks. The abstract reports lower energy and latency relative to its evaluated accelerators. Those comparisons concern its architecture and workloads, not a generic fixed-width matrix interface.

Along with [PAQ](2023-lee-polar-form-aware-quantization.md), this prevents a novelty claim based merely on replacing rectangular complex arithmetic with a quantized hardware representation. A comparison needs the actual activation encoding, conversion/accumulation costs, training requirements and scheduling assumptions. The abstract does not establish a current-input three-form range controller, nor prove one absent. Cartesian coherent INT8 and polar shift arithmetic have distinct numerical contracts; neither their quality nor energy can be transferred without implementation evidence.
