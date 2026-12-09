# Coordinated Mixed-Precision KV Cache Quantization for Efficient LLM-based Multi-agent Systems

- Citation key: `huang2026comixkv`.
- Authors: Weizhong Huang; Jinchao Zhang; Xiawu Zheng.
- Version: arXiv2611.10096v1,6November2026; preprint.
- Source: [primary text](https://arxiv.org/html/2611.10096v1).
- Reviewed: 2026-12-09. Focused reading of Sections3.2,4.1–4.3 and AppendixE.1. Complete allocation proofs and implementation not audited; results not reproduced.

## Mechanism and comparison boundary

CoMixKV estimates sensitivity from recent query magnitudes and key/value
group ranges, then allocates widths jointly across resident agent caches under
a physical-byte budget. Observations are online; calibration data and trial
quantization are not required. Sealed blocks keep their widths.

The attention bound assumes exact group endpoints, uniform nearest rounding
and ideal arithmetic on the observed window. Using its coefficient for future
blocks is explicitly a planning surrogate. It does not certify their actual
errors or final task quality.

Live range-based sensitivity and byte-constrained allocation are existing
mechanisms. The inspected construction differs from observing realized
probability-code errors. That distinction alone establishes neither novelty
nor an efficient controller. GPU/cache results do not establish energy on a
fixed-array compute datapath.
