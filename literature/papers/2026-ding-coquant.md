# CoQuant: Joint Weight-Activation Subspace Projection for Mixed-Precision LLMs

- Citation key: `ding2026coquant`.
- Authors: Ding, Zhe; Pan, Su; Pan, Duowei.
- Source: [primary text](https://arxiv.org/html/2604.26378v1).
- Reviewed: 2026-12-10. **Focused primary reading**: Sections 3.2 and Appendix A.2–A.3; calibration and limitations. Version 1, 29 April 2026. No reproduction.

## Mechanism and comparison boundary

Joint activation/weight covariance determines a protected subspace. The objective
uses first-order error modeling and an isotropic noise approximation; dropping
a quadratic subspace-energy penalty produces the weighted-PCA surrogate.
Input-sharing projections are prepared together. Calibration supplies activation
statistics, and dedicated practical kernels remain future work in this version.

This is a strong control for receiver-aware subspace protection. It does not
supply a deterministic lower bound on each current row's output norm. A cheap
live witness addresses different information and guarantees, but projection
algebra alone is not new. Charge its metadata, scalar work and dataflow, and
compare against both ordinary quantization and prepared subspace methods.
