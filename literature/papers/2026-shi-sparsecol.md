# SparseCol: A 1320 BTOPS/W Precision-scalable NPU Exploiting Training-free Structured Bit-level Sparsity and Dynamic Dataflow

- Citation key: `shi2026sparsecol`.
- Authors: Man Shi; Vikram Jain; Weijie Jiang; Chao Fang; Antony Joseph; Wim Dehaene; Marian Verhelst.
- Publication: JSSC, 2026; DOI `10.1109/JSSC.2025.3636451`; author version `2606.16016v1`.
- Source: [paper](https://arxiv.org/abs/2606.16016v1); [full text](https://arxiv.org/html/2606.16016v1).
- Reviewed: 2026-12-04. Status: **full-text focused reading**.
- Reading focus: Sections II-B, III, IV, V-B/C and VI-A/B. Primary full-text HTML, without downloading the large illustrated PDF.

## Mechanism and relevance

Sign-magnitude weight groups expose entirely zero bit columns. Optional lossy
Bit-Flip preparation regularizes surviving columns; indexed bit-serial units
compute directly from compressed weights. Four selectable spatial-unrolling
patterns trade utilization against dispatcher complexity. Memory prefetch,
index/sign placement and fusion are substantive parts of the design.

## Transfer limits

This is fabricated 16nm hardware. BTOPS normalizes by operand bit widths; the
peak number is not comparable directly to ordinary matrix TOPS/W. Peak tests
use a Gaussian-operand convolution and specified voltage/frequency points.

Prepared weight sparsity is distinct from autonomous activation-range control.
For dynamic attention operands, the design provides dense mode and bit-layout
reordering. “Dynamic dataflow” denotes supported mappings selected by layer
characteristics, not evidence of a current-outlier precision algorithm. The
paper makes generic precision/sparsity/memory/dataflow combination an inadequate
novelty claim, while leaving specific online activation mechanisms to compare.
