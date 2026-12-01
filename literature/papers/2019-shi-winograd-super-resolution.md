# Winograd-based Real-time Super-Resolution System on FPGA

- Citation key: `shi2019winogradsr`.
- Authors: Bizhao Shi; Zhucheng Tang; Guojie Luo; Ming Jiang.
- Publication: International Conference on Field-Programmable Technology, 2019.
- Source: [publisher](https://doi.org/10.1109/ICFPT47387.2019.00083); [author PDF](https://ceca.pku.edu.cn/docs/20200209103230956113.pdf).
- Reviewed: 2026-12-01. Status: **full-text focused reading**.
- Reading focus: Sections III-B, III-C and IV-A; numerical tables not independently checked. Subsequent PDF retrieval timed out.

## Mechanism and relevance

FTConv partitions transposed-convolution filters by output phase, computes
smaller convolutions and interleaves their outputs. A modified Winograd
formulation changes boundary handling. A separate dispatcher uses image-block
total variation to choose a neural or interpolation path.

## Limits and comparison

The decomposition addresses zero-insertion transposed convolution, which
differs from nearest2 repetition. It establishes prior art for combining
upsampling decomposition, Winograd and hardware scheduling; the paper's
input-dependent dispatcher also prevents a broad adaptive-path novelty claim.
It does not establish our proposed live source INT4/INT8 gate or a quality
guarantee for quantized diffusion decoders. Do not transfer reported FPGA
throughput to another matrix core or assume different phase inputs share
one packed matrix argument for free.
