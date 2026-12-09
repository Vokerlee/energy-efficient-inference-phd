# FreqMoE: Dynamic Frequency Enhancement for Neural PDE Solvers

- Citation key: `chen2025freqmoe`.
- Authors: Chen, Tianyu; Zhou, Haoyi; Li, Ying; Wang, Hao; Zhang, Zhenzhe; Zhu, Tianchen; Zhang, Shanghang; Li, Jianxin.
- Source: [primary text](https://ijcai.org/proceedings/2025/0818.pdf).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections 3.1–3.3 and architecture Figure 2. No reproduction.

## Mechanism and research boundary

Frequency chunks feed a trained top-K expert gate. High-frequency experts
share a low-frequency base and add low-rank weight changes. Training and sparse
expert selection are integral to the architecture, rather than an unchanged
network with a transparent arithmetic substitution.

This supplies an existing input-dependent spectral routing comparator. Generic
frequency gating is not a new unoccupied idea. A calibration-free controller
for a fixed pretrained operator would address a different contract, but needs
its own useful decision rule and comparison against this architecture, static
spectral support and dense execution. Parameter savings alone do not measure
live array traffic, energy or dispatch cost.
