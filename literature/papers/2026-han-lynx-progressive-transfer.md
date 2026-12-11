# Lynx: Progressive Speculative Quantization for accelerating KV Transfer in Long-Context Inference

- Citation key: `han2026lynxtransfer`.
- Authors: Wenchen Han; Gingfung Matthew Yeung; Marco Barletta; William Toner; Amory Hoste; Adam Barker.
- Version: arXiv:2607.01831v1, 2 July 2026; preprint. Distinct from RT-Lynx.
- Source: [primary text](https://arxiv.org/html/2607.01831v1).
- Reviewed: 2026-12-11. Focused reading: Sections 4.1–4.3/Algorithm 1 and Section 5; compression and verification code not reproduced.

## Mechanism and comparison boundary

Splits a hierarchical nonlinear KV encoding into anchor and residual streams.
Speculative decoding starts with the anchor while residual transfer continues;
a target forward pass verifies drafts after reconstruction. Section 5 identifies
the higher-precision target as INT8 KV, so equivalence to that target must be
distinguished from empirical closeness to BF16.

Progressive representation availability and verification are established prior.
Nonlinear code indices are not directly ordinary integer matrix operands;
decompression and verification are paid. Transfer/computation overlap addresses
a different bottleneck from reducing total work in compute-bound inference.
This useful neighboring mechanism does not itself establish a systolic energy
gain, a free refinement path or a no-replay numerical certificate.
