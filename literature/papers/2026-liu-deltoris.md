# Deltoris: Enabling Real-time VLA Inference in Embodied AI via Bit-level Sparsity and Speculative Inference

- Citation key: `liu2026deltoris`.
- Authors: Zheng Liu; Zeyu Guo; Zihan Liu; Anbang Wu; Han Zhao; Fangxin Liu; Zhezhi He; Yinhe Han; Jingwen Leng; Minyi Guo; Yiming Gan; Yu Feng.
- Version: arXiv2608.04428v1,5 August2026; no final venue inferred from placeholder DOI/ISBN.
- Source: [primary full text](https://arxiv.org/html/2608.04428v1).
- Reviewed:2026-12-07. **Full-text focused reading**, Sections4–5,6.2–6.3 and7. Results not reproduced.

## Mechanism and comparison boundary

Uses temporal activation differences, sign-magnitude bit sparsity, retained previous outputs and one-dimensional systolic execution. Speculative verification batches address added traffic. Nonlinear operations require full activation reconstruction; self-attention uses a separate path. Evaluation combines implementation-based estimates and simulation, rather than measured production silicon.

Temporal differential matmul plus bit-sparse hardware and memory mitigation is prior work. Its cross-action reuse is distinct from merely reusing denoising timesteps, but neither establishes our current-row quantizer or im2col path.

The real-valued differential identity alone does not establish bitwise equality under changing quantization scales, intermediate rounding or cached-state compression. Those semantics need explicit inspection before transferring its accuracy claims. Full-tensor retention, verification, encoding and reconstruction costs remain relevant with our64MiB/2MiB hierarchy. Neither the paper's operation savings nor its GPU comparison is a target-chip timing or energy result.
