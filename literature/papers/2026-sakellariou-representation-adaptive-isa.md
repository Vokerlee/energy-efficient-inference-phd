# A Reconfigurable and Representation-Adaptive ISA-Based Architecture for Efficient DNN Acceleration

- Citation key: `sakellariou2026rnsisa`.
- Authors: Vasilis Sakellariou; Vassilis Paliouras; Ioannis Kouretas; Hani Saleh; Thanos Stouraitis.
- Version: arXiv:2607.04475v1, 2026-07-05; preprint.
- Source: [primary text](https://arxiv.org/html/2607.04475v1).
- Reviewed: 2026-12-09. Focused primary reading: II-F, III-B–III-D and dataflow descriptions; RTL/power results not reproduced.

## Mechanism and comparison boundary

Exposes precision control through an ISA with decoupled fetching, tensor
processing and post-processing. Activation modes are 4/8 bits; weight precision
spans 3–8 bits. Layer-wise quantization uses OBC and dynamic programming, then
maps formats to subsets of a prepared residue basis. Unused residue channels
are gated. This is actual hardware precision support, not live activation-range
inference of a safe residue count.

Basis selection includes synthesized MAC and auxiliary-unit costs. The example
base contains 9 and 32. Such low-cost moduli cannot directly invert denominators
containing 2 or 3 in a rational Winograd transform; combining the two algorithms
requires another valid representation or paid lifting. Generic ISA-controlled
residue precision is already prior work. Results were not reproduced.
