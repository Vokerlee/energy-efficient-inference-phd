# DPACS: Hardware Accelerated Dynamic Neural Network Pruning through Algorithm-Architecture Co-design

- Citation key: `gao2023dpacs`.
- Authors: Yizhao Gao; Baoheng Zhang; Xiaojuan Qi; Hayden Kwok-Hay So.
- Publication: ASPLOS2023, volume2, pp.237–251.
- Source: [primary record](https://hub.hku.hk/handle/10722/324825).
- Reviewed:2026-12-04; access scope explicitly limited below.

## Mechanism and comparison boundary

The institutional/publisher abstract describes input-dependent spatial/channel pruning, an FPGA dataflow engine, channel-mask precomputation to reduce I/O, and an inter-layer pipeline for sparse indexing. Evaluation covers ResNet-family networks and two architecture variants. It directly establishes that dynamic pruning, memory access and specialized dataflow must be designed together; theoretical operation removal alone is insufficient.

Use it as a hardware comparator for mask acquisition, sparse indexing, pipeline costs and end-to-end evaluation. The inspected abstract does not establish the detailed mask predictor, training/calibration requirements, arithmetic guards or applicability to another array. Do not label its entire policy offline merely because one mask-precomputation mechanism exists. This record is explicitly abstract-level: the repository offers no full-text attachment, and publisher PDF access failed. No measured ratios are transferred to our hardware.
