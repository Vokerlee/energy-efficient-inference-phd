# Cosmos framework: Wan2.2 streaming VAE cache implementation

- Citation key: `nvidia2026cosmoswancache`.
- Author: NVIDIA contributors.
- Primary source: [author source](https://github.com/NVIDIA/cosmos-framework/blob/62532c775c801084860f18402a1181c4bc4914a7/cosmos_framework/model/generator/tokenizers/wan2pt2_vae_4x16x16.py).
- Evidence: source reading at commit62532c775c801084860f18402a1181c4bc4914a7, accessed2026-12-01. Focused on `_contiguous_clone`, `_update_cache_and_apply`, `CausalConv3d` and residual blocks; no execution.

## Existing cache ownership

The implementation keeps the last two input frames per causal layer, clones
them into independent storage, combines short chunks with prior history and
prepends history before convolution. It explicitly distinguishes a contiguous
view from a clone that owns its storage. Channels-last paths add conditional
layout handling.

This supports a concrete baseline for persistent-cache experiments: cached
frames and current inputs have separate ownership and lifetimes. Avoiding a
copy must not keep an entire larger activation alive through a view. Changing
cache storage must preserve reset, first-chunk and partial-history behavior.

## Boundary

These inspected helpers store ordinary tensors; they do not establish the
proposed compressed delayed-rounding cache. The repository is a software
implementation, not a measured hardware-energy result. Broad source-layout
optimization and cache reuse are already present.
