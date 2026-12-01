# BISWSRBS: A Winograd-based CNN Accelerator with a Fine-grained Regular Sparsity Pattern and Mixed Precision Quantization

- Citation key: `yang2021biswsrbs`.
- Authors: Tao Yang; Zhezhi He; Tengchuan Kou; Qingzheng Li; Qi Han; Haibao Yu; Fangxin Liu; Yun Liang; Li Jiang.
- Publication: ACM TRETS 14(4), article 18, 1–28, 2021.
- Source: [publisher record](https://doi.org/10.1145/3467476).
- Reviewed: 2026-12-01. Status: **publisher abstract screening only**.
- Full architecture/numerical contracts were not examined.

## Established overlap

Combines Winograd-domain structured weight pruning, mixed precision and an
FPGA accelerator. The abstract describes sub-row-balanced sparsity to improve
parallelism and memory access, followed by mixed-precision quantization with
layer-wise bit widths. Training/pruning changes the model before deployment.

## Comparison boundary

The broad combination of Winograd, sparsity, quantization and hardware is
already published. Do not present it as new by itself. This screening does
not determine its exact execution granularity, activation observation policy
or overflow handling; those require full-text reading. Structured trained
weight sparsity differs from transient zeros/range exceptions created by
current activation transforms. Publisher performance comparisons do not give
energy costs for another array or a causal video pipeline.
