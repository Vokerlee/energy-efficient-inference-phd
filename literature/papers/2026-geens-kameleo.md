# Kameleo: In-Situ Activation-Precision Selection for Bit-Serial LLM Accelerators

- Citation key: `geens2026kameleo`.
- Robin Geens; Thomas Debelle; Marian Verhelst; Chao Fang.
- arXiv:2611.25971v1, 19 November 2026; preprint.
- [Primary text](https://arxiv.org/html/2611.25971v1).
- Reviewed 7 December 2026: Sections II–III and IV-A/B/E. Refreshed
  15 December: Equation 1, II-B, III-A and IV-A's search-emulation statement.
  Experiments and RTL results were not reproduced.

## Mechanism and comparison boundary

Captures reduced-mantissa results during full bit-serial computation and
locks per-GEMM precision after two workload-prefix passes. The host aggregates
local output-error flags. This is direct prior for runtime label-free selection
without separate candidate GEMMs; it differs from a pre-GEMM current-block
choice. Prefix captures, registers and selection passes still have costs.

Search uses observed monotone aggregate error curves; the software/hardware
search equivalence is stated under that monotonicity. Prefix availability
alone does not prove a universal accuracy order. Neither this distinction nor
signed-residual cancellation demonstrates failure on the reported workloads.
Truncation, shared exponents, weight formats, reduction arithmetic and the
aggregate acceptance rule must match before a theoretical comparison.
A conventional parallel systolic array does not expose these prefixes
automatically, and its costs cannot be inferred from the reported bit-serial
architecture. The local rule supports empirical quality results, not a
universal network-error guarantee.
