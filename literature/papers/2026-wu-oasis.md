# OASIS: Outlier-Aware LUT-Based GEMM with Dual-Side Quantization for LLM Inference Acceleration

- Citation key: `wu2026oasis`.
- Authors: Xueying Wu; Baijun Zhou; Zhihui Gao; Yuzhe Fu; Qilin Zheng; Yintao He; Hai Li.
- Version: arXiv2507.23035v4,2 June2026; ISCA2026.
- Source: [primary record](https://arxiv.org/html/2507.23035v4).
- Reviewed:2026-12-06. **Full-text focused reading**, SectionsIII, IV-D and V-D6–7. Results not reproduced.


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
