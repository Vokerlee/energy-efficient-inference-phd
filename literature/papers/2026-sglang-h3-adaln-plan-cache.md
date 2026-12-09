# SGLang: MiniMax H3 AdaLN Plan Cache

- Citation key: `sglang2026adalncache`.
- Author: SGLang contributors.
- Type: primary implementation source, not a research paper.
- Version: commit `5db474a0069a2f1dbf2890c58c00d93f7246f225`, 28 November 2026.
- Source: [pinned implementation](https://github.com/sgl-project/sglang/blob/5db474a0069a2f1dbf2890c58c00d93f7246f225/python/sglang/multimodal_gen/runtime/models/dits/minimax_h3_adaln_cache.py).
- Reviewed: 2026-12-09. **Focused source reading**, `_plan_key`, host-tier contract, allocation, `build`, `_project_plans_from_checkpoint` and invalidation. Not installed or executed; comments' numerical observations not reproduced.

## Mechanism and limits

Builds needed timestep plans in a layer-wise streaming weight pass. Exact FP32
timestep bit patterns identify plans. Bounded GPU/host storage, group eviction,
rebuilds and weight-change invalidation are explicit mechanisms.

Importantly, weight reuse does not require merging every plan into one large
GEMM. The code preserves each plan's original batch size and tensor-parallel
output partition because changed dispatch shapes can change arithmetic.
An FP32 guard controls TF32 during preparation.

Schedule-specific AdaLN preparation and finite cache management are therefore
implemented prior art. Numerical identity and cost need separate checks for
another runtime or array; neither an exact implementation nor a large weight
capacity saving is reproduced by this reading.
