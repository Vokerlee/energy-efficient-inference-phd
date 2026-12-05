# A high-energy-efficiency object detection accelerator based on the winograd algorithm and deep configurable row cache

- Citation key: `xue2026rowcache`.
- Authors: Ping Xue; Qizhi Hu.
- Publication: Integration 110, 102772; September 2026.
- Source: [A high-energy-efficiency object detection accelerator based on the winograd algorithm and deep configurable row cache](https://www.sciencedirect.com/science/article/pii/S0167926026001276). [DOI](https://doi.org/10.1016/j.vlsi.2026.102772); Crossref author/issue metadata verified.
- Reviewed: 2026-12-05. Reading status: **Publisher abstract/highlights and section snippets; detailed buffer, scheduling and quantization algorithms unread.**

## Mechanism and comparison boundary

The publisher describes fixed 3×3 Winograd transforms, a tapped programmable row buffer/ring, layer-dependent reuse modes and eight-bit weights/activations. This directly overlaps the broad proposal to combine convolution algorithms, buffer organization and dataflow selection. Dynamic layer reconfiguration is distinct from choosing precision from current values, but unread details prevent a definitive absence claim. Do not copy the inconsistent accuracy figures across its abstract/highlights; no result was reproduced. Compare actual write/read concurrency, residency and selection rules before extending this design.
