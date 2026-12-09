# Data Locality Optimization of Depthwise Separable Convolutions for CNN Inference Accelerators

- Citation key: `wu2019depthwiselocality`.
- Authors: Hao-Ning Wu; Chih-Tsun Huang.
- Publication: DATE 2019, six-page proceedings paper.
- Source: [official proceedings PDF](https://past.date-conference.com/proceedings-archive/2019/pdf/0715.pdf).
- Reviewed: 2026-12-09. **Focused full-text reading**: Sections IV–V and evaluation assumptions; DRAMSim2 results not reproduced.

## Mechanism and comparison boundary

Explores scan orders, fragmented tiles and finite-buffer constraints. Fuses
consecutive pointwise layers through tiled partial sums, including an
intervening depthwise convolution and its retained state/filter storage.
Thus pointwise–depthwise–pointwise fusion and joint retention/recomputation
are established accelerator mechanisms.

Its modeled off-chip DRAM accesses and DRAMSim2 configuration must not be
relabelled as accesses to another architecture's on-chip general memory.
The inspected formulas require a declared loop order and buffers; a single
tensor-size comparison is insufficient. They do not establish our proposed
runtime numerical-width policy, fixed-return interface or bank service.
Conversely, an additional live quantizer does not by itself make ordinary
fusion a new contribution. Compare complete strong raw schedules first.
