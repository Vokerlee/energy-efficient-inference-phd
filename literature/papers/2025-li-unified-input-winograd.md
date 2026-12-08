# An Efficient Convolutional Neural Network Accelerator Design on FPGA Using the Layer-to-Layer Unified Input Winograd Architecture

- Key: `li2025unifiedwinograd`; Jie Li, Yong Liang, Zhenhao Yang, Xinhai Li.
- Electronics 14(6), 1182, 2025; [primary text](https://doi.org/10.3390/electronics14061182).
- Reviewed 2026-12-08: focused full-text reading, Sections 3.3–5.2.

## Mechanism and comparison boundary

Decomposable Winograd uses uniform 6x6 inputs, reused shift/add expressions,
a three-stage transform pipeline, column-indexed processing elements and
configured input-buffer reuse. The paper's “layer-to-layer” transformation
describes transform stages; it does not by itself establish fused network
operators without intermediate storage.

Evaluation uses VGG-16/ResNet-18 and 8-bit PINT; power comes from Vivado analysis.
It does not demonstrate our symmetric INT8 scale/return contract or autonomous
current-input range policy. Reuse loaders, transform pipelining and array
reconfiguration are strong hardware precedents. Port counts, retained state,
scale timing and output arithmetic still require matched comparisons. Published
equations require independent checking before reuse; results were not reproduced.
