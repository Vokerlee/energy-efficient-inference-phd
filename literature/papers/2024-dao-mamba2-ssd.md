# Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality

- Citation key: `dao2024mamba2ssd`.
- Authors: Tri Dao; Albert Gu.
- Version: arXiv:2405.21060v1, 31 May 2024.
- Sources: [paper](https://arxiv.org/html/2405.21060v1); pinned [block implementation](https://github.com/state-spaces/mamba/blob/e9594ce1c732d97440f0332fdc43170a2294dbfa/mamba_ssm/modules/mamba2.py) and [gated normalization](https://github.com/state-spaces/mamba/blob/e9594ce1c732d97440f0332fdc43170a2294dbfa/mamba_ssm/ops/triton/layernorm_gated.py).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections 6–7; implementation defaults, unfused forward and normalization reference. Results not reproduced.

## Mechanism and boundary

SSD connects selective recurrences and structured attention and supplies a
matrix-friendly chunked algorithm. Section 7.1 makes input and selectivity
projections parallel, unlike Mamba-1, and adds normalization before the final
projection. This establishes dependencies, not a precision-selection policy.

The pinned implementation emits `[z, x, B, C, dt]`; depthwise convolution and
SiLU process `x/B/C`. Defaults include state width 128, head width 64, expansion
two and gating before RMSNorm. The skip term carries content directly to the
readout. Any approximation analysis must include these paths and normalization.
Language-model GPU speedups do not establish energy savings or compute-bound
vision applicability on a different accelerator.
