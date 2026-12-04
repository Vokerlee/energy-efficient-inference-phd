# Profiling-Free Mixed-Precision Quantization for MoE LLMs via Fuzzy Rule Interpolation

- Citation key: `qi2026frimxmoe`.
- Authors: Huachen Qi; Ruiyu Zhuo; Bowen Shi; Xiang Chang; Fei Chao; Changjing Shang; Qiang Shen.
- Publication: ACL 2026, pp.21484–21499; DOI10.18653/v1/2026.acl-long.982.
- Source: [primary record](https://aclanthology.org/2026.acl-long.982/); [PDF](https://aclanthology.org/2026.acl-long.982.pdf).
- Reviewed: 2026-12-04; **full-text focused reading** of abstract, Sections3.2.2–3.2.5/4 and AppendixB algorithm; not reproduced.

## Mechanism and comparison boundary

Sparse expert/sub-layer calibration anchors supply error and hardware-conditional
cost predictions through fuzzy interpolation. Calibration also supplies expert
activation frequencies. Lagrangian relaxation separates allocation into local
bit choices; binary search adjusts the multiplier (Eqs.6–8). The resulting
assignment belongs to model preparation, rather than a demonstrated causal
current-packet hardware controller. “Profiling-free” does not mean calibration-free.

Use as a concrete comparator for dual-price mixed-precision allocation and
cost-aware prediction. Those general ideas cannot establish novelty. A bounded
integer controller using current code errors, row omission and actual packet
storage needs separate comparison, quality validation and implementation costs.
Conversely, an offline allocation result does not settle that hardware problem.
Discrete feasibility and global primal optimality must also be distinguished;
monotonic multiplier search alone does not establish the latter.
