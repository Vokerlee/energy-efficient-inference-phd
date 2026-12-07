# Kameleo: In-Situ Activation-Precision Selection for Bit-Serial LLM Accelerators

- Citation key: `geens2026kameleo`.
- Authors: Robin Geens; Thomas Debelle; Marian Verhelst; Chao Fang.
- Version: arXiv2611.25971v1,19 November2026; preprint.
- Source: [primary full text](https://arxiv.org/html/2611.25971v1).
- Reviewed:2026-12-07. **Full-text focused reading**, SectionsII–III andIV-A/B/E. Results not reproduced.

## Mechanism and comparison boundary

Captures reduced-mantissa candidates during full bit-serial computation, checks local output deviations and locks per-GEMM precision after two workload-prefix passes. The host aggregates hardware counts. Runtime label-free selection without separate candidate GEMMs is therefore direct prior; online warmup differs from a decision for each current activation block.

Candidate registers and selection passes cost hardware and work. A conventional parallel systolic array does not expose the same prefixes automatically. The reported accelerator-area overhead is smaller than the MXU overhead; neither transfers to our array.

The local tolerance supports empirical quality results, not a universal network-error guarantee. Search relies on observed monotonic aggregate error curves: signed weighted residual cancellation means generic per-output monotonicity requires separate justification. This observation does not contradict the measured curves or reproduce a failure. Compare retained state, control cadence, current-block adaptation and full-system costs before claiming novelty.
