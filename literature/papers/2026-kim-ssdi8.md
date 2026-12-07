# SSDi8: Accurate and Efficient 8-bit Quantization for State Space Duality

- Citation key: `kim2026ssdi8`.
- Authors: Hyunwoo Kim; Byoungchan Ko; Minseok Kang; Minwoo Kim; Dongjin Lee; Jaehoon Lee; Sungroh Yoon; Dahuin Jung.
- Version: arXiv2608.21952v1,22August2026.
- Source: [primary text](https://arxiv.org/html/2608.21952v1).
- Reviewed: 2026-12-07; focused Section4.2,quantization setup,AppendixB. Not reproduced.

## Mechanism and boundary

Reuses quantized activations across SSD modules, moves elementwise scaling to
a compatible operand and stores INT8 states instead of intermediate FP16.
Some operations retain floating-point execution. Reported setup uses static
symmetric quantization and sequentially estimated output-channel mean correction,
with damping; it differs from current-row mean repair without activation fitting.

Persistent representation, conversion placement, axis-aware quantization and
mean correction are established combined optimizations. Use as a memory/dataflow
comparator, while charging transient storage and consumer compatibility. Mamba-2
GPU results do not establish energy or systolic scheduling for generative models.
A useful contribution needs a concrete new online mechanism or constrained
execution result, rather than relabeling this general combination.
