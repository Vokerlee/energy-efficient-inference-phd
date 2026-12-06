# FlexiQ: Adaptive Mixed-Precision Quantization for Latency/Accuracy Trade-Offs in Deep Neural Networks

- Citation key: `kim2026flexiq`.
- Authors: Jaemin Kim; Hongjun Um; Sungkyun Kim; Yongjun Park; Jiwon Seo.
- Version/publication: EuroSys 2026, pp.1298–1313; DOI10.1145/3767295.3769351; arXiv2510.02822v1, 3 October 2025.
- Source: [primary full text](https://arxiv.org/html/2510.02822v1); [publication record](https://doi.org/10.1145/3767295.3769351).
- Reviewed: 2026-12-06. Status: **full-text focused reading**.
- Reading focus: Sections 3–5, 7, 8.3 and 8.9.

## Mechanism and comparison boundary

FlexiQ changes the low-bit channel ratio online in response to request load.
Channels are ranked using prepared range/error statistics and evolutionary
search on sample data. Nested channel sets and static reordering support
switching ratios; residual branches require explicit runtime alignment.

Bit extraction positions are normally prepared. An optional online mode uses
channel-wise bitwise OR to find unused leading bits, so the complete design
must not be classified as wholly offline. This differs from an autonomous
per-current-row carry-budget rule without activation calibration.

The implementation extends DNNWeaver v2 for mixed 4/8-bit computation and uses
a CUTLASS-based mixed-precision GPU kernel. It is an important practical vision
comparator for live bit lowering and ISA/runtime support. Workload-driven ratio
selection does not by itself establish an energy-aware decision from current
source statistics. Conversely, configurable precision alone is not a new
hardware contribution. Compare preparation, optional finetuning, layout and
residual handling, bit extraction, actual execution granularity and full-model
quality. None of its latency results measures our array's energy or port costs.
