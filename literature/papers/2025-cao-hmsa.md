# HMSA: High-Performance Heterogeneous Mixed-Precision CNN Systolic Array Accelerator on FPGA

- Citation key: `cao2025hmsa`.
- Authors: Yongxiang Cao; Hongxu Jiang; Huiyong Li; Yu Tang; Dongcheng Shi; Guocheng Zhao.
- Publication: ACM Transactions on Embedded Computing Systems24(5s), article107, 27pages; published2025-09-26.
- Primary source: [HMSA: High-Performance Heterogeneous Mixed-Precision CNN Systolic Array Accelerator on FPGA](https://doi.org/10.1145/3759458).
- DOI: 10.1145/3759458.
- Reviewed:2026-12-05. Reading status: **Publisher-indexed abstract and focused excerpts from Sections2.1,3.1–3.3 and experimental bit-width selection; direct HTML access failed. Full-text exhaustive reading and reproduction not claimed.**

## Mechanism and comparison boundary

The examined design combines DSP packing, LUT compute and heterogeneous systolic execution. Its hardware cost model removes precision combinations that lose accuracy without improving supported throughput; deployment then requantizes layers with the selected widths. Thus spending available precision inside a hardware performance plateau is established prior art. The reported flow is architecture-guided layer search, not evidence for a current-activation range controller.

Compare exact supported multiplication/accumulator layouts and resource costs before transferring its FPGA packing result to a fixed-width ASIC. Our unchanged two-digit occupancy observation alone is not a new policy. Inspect full control/calibration details before asserting any narrower distinction. Published results were not reproduced.
