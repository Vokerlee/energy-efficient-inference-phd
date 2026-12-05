# CUDA Tensor Map API: im2col and width-oriented im2col loads

- Citation key: `nvidia2026tmaim2col`.
- Author: NVIDIA.
- Source: [CUDA Driver API, Tensor Map Object Management](https://docs.nvidia.com/cuda/cuda-driver-api/cuda_driver_api/group__CUDA__TENSOR__MEMORY.html).
- Version/read date: rendered CUDA13.5 documentation,2026-12-06.
- **Focused documentation reading:** `cuTensorMapEncodeIm2col`, `cuTensorMapEncodeIm2colWide`, layout, bounds, interleave and swizzle constraints. No implementation reproduced.

## Mechanism and comparison boundary

Software specifies a tensor-map descriptor; TMA performs the corresponding
addressed transfers. The ordinary im2col API exposes spatial bounds, channels
per pixel, pixels per column, traversal strides and bank swizzles. Its channel
extent is at most256. Interleaved channel layouts are documented.

The width-oriented API specifies NWC/NHWC/NDHWC source layouts and requires
compute capability10.0, versus9.0 for the ordinary descriptor API. This is
an existing hardware gathering comparator; explicitly materialized im2col is
insufficient as the sole baseline.

These APIs describe memory mapping, not autonomous activation-range selection.
Their descriptors neither prove our proposed bank/port schedule nor establish
its energy benefit. Layout, supported types, dimensions and conversion costs
must be matched before transferring an algorithm to another accelerator.
