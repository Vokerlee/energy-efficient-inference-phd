# NVIDIA Model Optimizer: shared-input quantization preparation

- Citation key: `nvidia2026sharedinputquantization`.
- Author: NVIDIA Model Optimizer contributors.
- Type: implementation source, revision `be1bfe5af2643c7746b826b0d705f4cd63c23b66`, committed 11 December 2026.
- Sources: [shared-input collection and fusion](https://github.com/NVIDIA/Model-Optimizer/blob/be1bfe5af2643c7746b826b0d705f4cd63c23b66/modelopt/torch/export/unified_export_hf.py), [quantization preparation](https://github.com/NVIDIA/Model-Optimizer/blob/be1bfe5af2643c7746b826b0d705f4cd63c23b66/modelopt/torch/export/quant_utils.py).
- Reviewed: 2026-12-11. **Focused source reading**: `collect_shared_input_modules`, `_shared_input_fusion_groups`, `_fuse_shared_input_modules`, `_fuse_qkv_linears_diffusion`, `preprocess_linear_fusion` and `fuse_prequant_layernorm`. Not installed, executed or benchmarked.

## Mechanism and comparison boundary

A preparation forward with quantizers disabled collects modules receiving the
same tensor. Fusion respects explicit grouping and format restrictions; the
diffusion path filters Q/K/V modules by their parent attention block.
Shared-input discovery and diffusion QKV handling are therefore existing
implementation mechanisms, rather than a new contribution from applying them
to video models.

The preparation helper averages available input prescales and updates the
affected weights, unifies scalar input maxima when present, and handles
selected weight/global maxima. Eligible LayerNorm parameters can absorb the
input prescale. These operations are prepared transformations, not an online
selector of channel scales from a current activation group.

A common-prescale/resmoothed-weight baseline must precede a claim that
independent layer preparation necessarily requires repeated source conversion.
Conversely, equal metadata alone does not demonstrate one physical conversion,
one SRAM read, equal codes for every format, or bitwise output equivalence.
Actual conversion placement, finite arithmetic and source lifetimes remain
separate implementation questions. No target-chip energy result is inferred.
