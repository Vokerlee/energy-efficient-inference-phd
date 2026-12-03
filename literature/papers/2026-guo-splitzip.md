# SplitZip: Ultra Fast Lossless KV Compression for Disaggregated LLM Serving

- Citation key: `guo2026splitzip`.
- Authors: Yipin Guo; Siddharth Joshi.
- Version: arXiv2605.01708v4,2026-11-13; NeurIPS2026 acceptance reported on arXiv.
- Source: [primary text](https://arxiv.org/html/2605.01708v4).
- Reviewed:2026-12-04. Focused primary full text: Sections3.1–3.5 and4.3.

## Mechanism and comparison boundary

A calibrated16-entry exponent codebook preserves BF16 sign and mantissa; sparse escapes restore uncommon exponents. Dense encoding, compaction and correction are separate work. This is lossless activation compression, not weight-only compression. Its target is KV transfer on GPUs; calibration, metadata and access pattern prevent direct transfer of its throughput to a calibration-free on-chip feeder.
