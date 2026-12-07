# OASIS: Outlier-Aware LUT-Based GEMM with Dual-Side Quantization for LLM Inference Acceleration

- Citation key: `wu2026oasis`.
- Authors: Xueying Wu; Baijun Zhou; Zhihui Gao; Yuzhe Fu; Qilin Zheng; Yintao He; Hai Li.
- Version: arXiv2507.23035v4,2 June2026; ISCA2026.
- Source: [primary record](https://arxiv.org/html/2507.23035v4).
- Reviewed:2026-12-06; refreshed2026-12-07. **Full-text focused reading**, SectionsIII, IV-D and V-D6–7. Results not reproduced.


## Mechanism and comparison boundary

Learns activation centroids offline and constructs Cartesian-product tables
for non-uniform weight/activation values. Orizuru identifies current token
extremes using shared-leaf comparison trees; a parallel branch compensates
outlier errors. OASIS-S instead uses prepared outlier thresholds.

Real-time hardware outlier detection and parallel compensation are therefore
established; calibration dependence does not make the entire design offline.
Our candidate must separately justify calibration-free carry selection and
its practical costs. The paper reports substantial reduction and merge energy,
so saved matrix calls or operand bytes alone cannot establish total energy
benefit. Its LLM operating points are not measurements of our convolution path.

## Top-k observer implementation and version identity

Primary IV-D and Figure10 reuse leaf comparisons between max/min trees. Each
tree retains input leaves and availability masks, pops extrema and updates
ancestors. The stated comparison count is1.5N+2k*log2(N); it does not establish
one whole activation vector per clock. Tree initialization, sequential update
dependencies, masks, retained values and multi-unit hierarchy need timing and
storage accounting for a different ingress width.

This is direct prior hardware for collecting both signed extrema online.
[LightNobel](2025-han-lightnobel.md) supplies a bitonic alternative with tracked
indices. Reusing an observer for range decisions still requires a distinct
quantization rule and full buffering/service comparison; top-k detection itself
is not a new contribution.

The [v1 record](https://arxiv.org/abs/2507.23035v1) uses the title KLLM: Fast LLM
Inference with K-Means Quantization. It is the same arXiv version family as
OASISv4, not a second independent source; do not combine its earlier performance
numbers with the revised evaluation. No observer was implemented or reproduced.
