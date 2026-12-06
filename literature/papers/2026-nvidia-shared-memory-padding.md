# CUDA shared-memory bank conflicts and padded layouts

- Citation key: `nvidia2026sharedpadding`.
- Author: NVIDIA.
- Source: [CUDA C++ Best Practices Guide](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/#shared-memory-and-memory-banks).
- Version/access: rendered CUDA13.5, 2026-12-06.
- **Focused documentation reading:** Sections10.2.3.1 and10.2.3.3; no implementation reproduced.

## Mechanism and comparison boundary

Explains conflict serialization and broadcast of identical addresses. Its
transpose example adds one column, changing a32-word stride to33 and removing
that example's bank conflict. The documented modern mapping uses32banks of
32-bit words. GPU bandwidth numbers are not accelerator energy/cycle estimates.

Padding is therefore an established layout control, not a new quantization
mechanism. Our hypothetical128-bank,16-bit source requires its own mapping,
capacity and writer/routing proof. Reserving129words for128BF16 values changes
addresses without changing precision. Test that control before attributing an
encoded source's conflict advantage to reduced numerical precision.
