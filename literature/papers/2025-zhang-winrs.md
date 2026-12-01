# WinRS: Accelerate Winograd Backward-Filter Convolution with Tiny Workspace

- Citation key: `zhang2025winrs`.
- Authors: Zhiyi Zhang; Junshi Chen; Jingwei Sun.
- Publication: ICPP2025,115–124; DOI10.1145/3754598.3754599.
- Primary source: [paper](https://doi.org/10.1145/3754598.3754599).
- Reviewed: 2026-12-01. Reading status: **Primary publisher-indexed abstract and Sections1–2 excerpts; direct full-text fetch returned403**.

## Contribution and comparison boundary

WinRS reduces multidimensional backward-filter convolution to one-dimensional
forms, selects/splits kernels, and fuses operations with small workspace.
The indexed method describes adaptive workload grouping, Tensor-Core
execution and mixed-precision transforms. Thus selecting one-axis filtering
for memory and utilization is established implementation work.

Its target is filter-gradient computation, not a forward-only decoder with
fixed weights. The inspected material does not settle current activation
range guards, integer four/five/direct selection or a producer rounding
contract. Those narrower mechanisms require comparison, not an absence
claim based on a different application. GPU speed and workspace results
cannot be copied into an on-chip SRAM or photonic energy estimate. Detailed
costs and all result tables were not audited or reproduced.
