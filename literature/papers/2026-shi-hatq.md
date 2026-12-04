# Hadamard-Domain Model Quantization for Learned Image Coding

- Citation key: `shi2026hatq`.
- Authors: Junqi Shi; Chongzhi Wang; Yiwen He; Ming Lu; Zhan Ma.
- Publication: Author preprint2608.01653v1,2026.
- Source: [primary text](https://arxiv.org/html/2608.01653v1).
- Reviewed:2026-12-04. Focused primary reading: SectionsIII-B,IV-B–E,V-D and AppendicesVII-C/VIII.

## Mechanism and transfer boundary

HaTQ pairs channel-domain Hadamard transforms with quantization. Transform choice is prepared by layer profiling; PTQ activation ranges remain input-dependent, whereas QAT ranges are frozen. Normalization is absorbed into adjacent fixed-point scales. Channel-scale alignment must precede inverse mixing, with explicit bias/nonlinearity handling.

This is a direct normalization-folding comparator, not a local M-axis row-pruning budget. Its portable online transform uses dense1x1 convolutions; dedicated add/subtract kernels remain future work. Reported TensorRT INT8 latency exceeds the matched INT8 baseline, demonstrating that quality gains need not imply deployment speed gains. These GPU measurements do not establish another array's energy.
