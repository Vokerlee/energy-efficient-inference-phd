# Optimizing the Wan VAE decoder for real-time world models

- Citation key: `reactor2026wandecoder`.
- Author: Reactor.
- Primary source: [author source](https://www.reactor.inc/blog/optimizing-wan-decoder).
- Evidence: author engineering report, accessed2026-12-01; publication date not established here. Full page inspected; no independent reproduction.

## Existing optimization baseline

The report combines channel-last execution, temporal chunk batching, fewer
padding/concatenation copies and upsampling changes. Its real-time world-model
workload makes decoding a major execution stage; this differs from assuming
50 denoising steps for every video request. Its reported GPU gains and extra
batching memory cannot be transferred to accelerator SRAM or energy.

The authors distinguish comparison against the original backend from comparison
against FP32. A rejected temporal-tap decomposition disagreed more with the
original while remaining similarly close to FP32. Numerical disagreement alone
does not identify which implementation is more accurate.

## Boundary

Copy/layout reduction and temporal batching are established comparators. The
page does not establish a compressed persistent cache with exact later INT
rounding. Source formats, cache ownership, finite buffers and quality remain
separate questions. This is not a peer-reviewed hardware result.
