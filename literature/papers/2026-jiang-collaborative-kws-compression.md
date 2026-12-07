# A Collaborative Multi-Compression Acceleration Mechanism for Neural Networks in Keyword Spotting

- Citation key: `jiang2026collaborativekws`.
- Authors: Junbang Jiang; Rui Pu; Jin Li; Man Zhu.
- Publication: Symmetry18(8),1387,2026; DOI10.3390/sym18081387.
- Source: [primary article](https://www.mdpi.com/2073-8994/18/8/1387).
- Reviewed2026-12-07: focused primary Sections2.2.1/3.8–3.9; no implementation reproduced.

## Mechanism and relevance

Combines calibrated Fisher/activation-outlier statistics, mixed-precision
allocation, structured pruning and distillation. Calibration uses gradients,
quantile truncation and EMA; allocation includes a hardware-cost proxy.
Thus joint compression and smoothed statistics are existing techniques, not
novelty by themselves. This is not evidence of calibration-free per-block
hardware decisions.

## Evaluation boundary

Jetson measurements execute TensorRT FP16 network bodies, excluding the front
end; they do not execute native mixed-bit sparse kernels. Ideal packed-weight
compression excludes sparse indices. The compressed/teacher latencies are
2.86/2.85ms, so compression does not establish a single-inference speedup.

Use the component/ordering ablations and explicit deployment boundary when
evaluating combined optimizations. Do not equate ideal storage, an analytical
cost proxy and measured physical data-path energy.
